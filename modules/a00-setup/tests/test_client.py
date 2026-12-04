"""Tests for timed_stream with a fake stream and a fake clock: no network, no API key, no cost."""

from contextlib import contextmanager
from types import SimpleNamespace

import pytest

from llmcli.client import RefusalError, timed_stream
from llmcli.pricing import cost_usd


class FakeClock:
    """Each call returns the next time from a list."""

    def __init__(self, times):
        self.times = list(times)

    def __call__(self):
        return self.times.pop(0)


def fake_stream(chunks, input_tokens=12, output_tokens=34, stop_reason="end_turn"):
    final = SimpleNamespace(
        usage=SimpleNamespace(input_tokens=input_tokens, output_tokens=output_tokens),
        stop_reason=stop_reason,
    )

    @contextmanager
    def opener():
        yield SimpleNamespace(text_stream=iter(chunks), get_final_message=lambda: final)

    return opener


def test_returns_full_text_and_tokens():
    text, r = timed_stream(fake_stream(["Hel", "lo"]), "claude-haiku-5-5", clock=FakeClock([0.0, 0.4, 2.0]))
    assert text == "Hello"
    assert (r.input_tokens, r.output_tokens) == (12, 34)
    assert r.model == "claude-haiku-5-5"
    assert r.stop_reason == "end_turn"


def test_ttft_is_measured_at_the_first_chunk_only():
    # clock: start 10.0, first chunk 10.3, end 12.0 -> ttft 0.3, total 2.0
    _, r = timed_stream(fake_stream(["a", "b", "c"]), "claude-haiku-5-5", clock=FakeClock([10.0, 10.3, 12.0]))
    assert r.ttft_s == pytest.approx(0.3)
    assert r.total_s == pytest.approx(2.0)


def test_cost_uses_pricing():
    _, r = timed_stream(fake_stream(["x"], 1000, 2000), "claude-sonnet-5-5", clock=FakeClock([0, 1, 2]))
    assert r.cost_usd == pytest.approx(cost_usd("claude-sonnet-5-5", 1000, 2000))


def test_on_text_sees_every_chunk_in_order():
    seen = []
    timed_stream(fake_stream(["a", "b", "c"]), "claude-haiku-5-5", on_text=seen.append, clock=FakeClock([0, 1, 2]))
    assert seen == ["a", "b", "c"]


def test_no_text_means_ttft_equals_total():
    _, r = timed_stream(fake_stream([]), "claude-haiku-5-5", clock=FakeClock([0.0, 3.0]))
    assert r.ttft_s == pytest.approx(r.total_s) == pytest.approx(3.0)


def test_refusal_raises():
    with pytest.raises(RefusalError):
        timed_stream(fake_stream(["I can't"], stop_reason="refusal"), "claude-haiku-5-5", clock=FakeClock([0, 1, 2]))

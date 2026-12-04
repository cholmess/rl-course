import math

import pytest

from llmcli.metrics import CallRecord, percentile, summarize


def rec(ttft, total, out=100, cost=0.01):
    return CallRecord("claude-haiku-5-5", 10, out, ttft, total, cost)


def test_percentile_single_value():
    assert percentile([5.0], 0) == 5.0
    assert percentile([5.0], 95) == 5.0


def test_percentile_interpolates():
    assert percentile([1, 2, 3, 4], 50) == pytest.approx(2.5)
    assert percentile([1, 2, 3, 4], 95) == pytest.approx(3.85)


def test_percentile_ignores_input_order():
    assert percentile([4, 1, 3, 2], 50) == pytest.approx(2.5)


def test_percentile_endpoints():
    assert percentile([3, 9, 1], 0) == 1
    assert percentile([3, 9, 1], 100) == 9


def test_percentile_does_not_mutate_input():
    xs = [3, 1, 2]
    percentile(xs, 50)
    assert xs == [3, 1, 2]


@pytest.mark.parametrize("p", [-1, 101])
def test_percentile_rejects_bad_p(p):
    with pytest.raises(ValueError):
        percentile([1, 2], p)


def test_percentile_rejects_empty():
    with pytest.raises(ValueError):
        percentile([], 50)


def test_p95_is_pulled_by_one_slow_call_but_p50_is_not():
    totals = [1.0] * 19 + [10.0]
    recs = [rec(0.2, t) for t in totals]
    s = summarize(recs)
    assert s["total_p50"] == pytest.approx(1.0)
    assert s["total_p95"] > 1.0


def test_summarize_keys_and_values():
    recs = [rec(0.5, 2.5, out=200, cost=0.02), rec(1.0, 3.0, out=100, cost=0.04)]
    s = summarize(recs)
    assert s["n"] == 2
    assert s["ttft_p50"] == pytest.approx(0.75)
    assert s["cost_mean"] == pytest.approx(0.03)
    assert s["cost_total"] == pytest.approx(0.06)
    # 200 / 2.0 = 100 tok/s and 100 / 2.0 = 50 tok/s -> median 75
    assert s["output_tokens_per_s"] == pytest.approx(75.0)


def test_summarize_skips_zero_generation_time_for_speed():
    recs = [rec(1.0, 1.0, out=0), rec(0.5, 1.5, out=100)]
    assert summarize(recs)["output_tokens_per_s"] == pytest.approx(100.0)


def test_summarize_speed_is_nan_when_no_call_has_generation_time():
    assert math.isnan(summarize([rec(1.0, 1.0)])["output_tokens_per_s"])


def test_summarize_rejects_empty():
    with pytest.raises(ValueError):
        summarize([])

import pytest

from llmcli.pricing import PRICES, UnknownModelError, cost_usd


def test_haiku_cost():
    # 1,000 input tokens at $0.10/M + 500 output tokens at $0.50/M
    assert cost_usd("claude-haiku-5-5", 1_000, 500) == pytest.approx(0.0001 + 0.00025)


def test_opus_one_million_each_way():
    p = PRICES["claude-opus-5-5"]
    assert cost_usd("claude-opus-5-5", 1_000_000, 1_000_000) == pytest.approx(p.input_per_mtok + p.output_per_mtok)


def test_output_tokens_cost_more_than_input():
    assert cost_usd("claude-sonnet-5-5", 0, 1000) > cost_usd("claude-sonnet-5-5", 1000, 0)


def test_zero_tokens_is_free():
    assert cost_usd("claude-sonnet-5-5", 0, 0) == 0


def test_unknown_model_raises_with_its_name():
    with pytest.raises(UnknownModelError, match="claude-made-up"):
        cost_usd("claude-made-up", 10, 10)


def test_negative_tokens_raise():
    with pytest.raises(ValueError):
        cost_usd("claude-haiku-5-5", -1, 0)

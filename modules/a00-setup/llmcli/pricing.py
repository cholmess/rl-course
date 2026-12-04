"""Token prices and the cost of one call.

Prices are US dollars per million tokens, Anthropic first-party API,
checked 2026-12-04. Check https://platform.claude.com/docs/en/about-claude/pricing
before you trust them for anything that matters: prices change.
"""

from __future__ import annotations

from dataclasses import dataclass

PER_MILLION = 1_000_000


@dataclass(frozen=True)
class Price:
    input_per_mtok: float
    output_per_mtok: float


PRICES: dict[str, Price] = {
    "claude-haiku-5-5": Price(input_per_mtok=0.10, output_per_mtok=0.50),
    "claude-sonnet-5-5": Price(input_per_mtok=2.00, output_per_mtok=10.00),
    "claude-opus-5-5": Price(input_per_mtok=4.00, output_per_mtok=20.00),
}


class UnknownModelError(ValueError):
    """Raised when we have no price for a model, instead of silently costing it at $0."""


def cost_usd(model: str, input_tokens: int, output_tokens: int) -> float:
    """Return the dollar cost of one call.

    Thinking tokens are billed as output tokens, and the API already counts them
    in `usage.output_tokens`, so `output_tokens` here includes them.
    """
    # TODO(A0): look up the model's price and compute the cost.
    # - Raise UnknownModelError (with the model name in the message) if the model is not in PRICES.
    # - Raise ValueError if either token count is negative.
    # - Cost = input_tokens * input price / 1M + output_tokens * output price / 1M.
    raise NotImplementedError

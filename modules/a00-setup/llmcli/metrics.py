"""One record per API call, and a summary over many calls."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class CallRecord:
    model: str
    input_tokens: int
    output_tokens: int
    ttft_s: float  # time to first text token, seconds
    total_s: float  # time until the stream finished, seconds
    cost_usd: float
    stop_reason: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def percentile(values: list[float], p: float) -> float:
    """The p-th percentile (0 <= p <= 100) with linear interpolation.

    Same definition as numpy.percentile's default ("linear"): sort the values,
    take the position (n - 1) * p / 100, and interpolate between the two
    neighbouring values.
    """
    # TODO(A0): implement it without numpy.
    # - Raise ValueError for an empty list or p outside [0, 100].
    # - percentile([5.0], any p) == 5.0
    # - percentile([1, 2, 3, 4], 50) == 2.5 ; percentile([1, 2, 3, 4], 95) == 3.85
    raise NotImplementedError


def summarize(records: list[CallRecord]) -> dict[str, float]:
    """Summarize many calls to the same model.

    Returns a dict with these keys:
      n, ttft_p50, ttft_p95, total_p50, total_p95,
      output_tokens_per_s  (median over calls of output_tokens / (total_s - ttft_s);
                            skip calls where total_s - ttft_s <= 0),
      cost_mean, cost_total
    """
    # TODO(A0): build the summary using percentile().
    # Raise ValueError for an empty list.
    raise NotImplementedError


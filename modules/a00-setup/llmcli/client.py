"""Stream one reply from Claude and measure it."""

from __future__ import annotations

import time
from collections.abc import Callable, Iterator
from contextlib import AbstractContextManager
from typing import Any, Protocol

from .metrics import CallRecord
from .pricing import cost_usd


class StreamLike(Protocol):
    """The part of the SDK's MessageStream that we use. Tests pass a fake with the same shape."""

    text_stream: Iterator[str]

    def get_final_message(self) -> Any: ...


class RefusalError(RuntimeError):
    """The model declined the request (stop_reason == "refusal")."""


def timed_stream(
    open_stream: Callable[[], AbstractContextManager[StreamLike]],
    model: str,
    on_text: Callable[[str], None] = lambda _t: None,
    clock: Callable[[], float] = time.perf_counter,
) -> tuple[str, CallRecord]:
    """Run one streamed call and return (full_text, CallRecord).

    `open_stream()` returns a context manager, like `client.messages.stream(...)`.
    `on_text` is called with every text chunk as it arrives (the CLI prints them).
    `clock` is injectable so tests can control time.
    """
    # TODO(A0):
    # 1. t0 = clock(), then open the stream with `with open_stream() as stream:`.
    # 2. Iterate stream.text_stream: on the FIRST chunk record ttft = clock() - t0;
    #    call on_text(chunk) for every chunk and collect the chunks.
    # 3. After the loop, final = stream.get_final_message(); total = clock() - t0.
    # 4. If final.stop_reason == "refusal", raise RefusalError.
    #    If no text ever arrived, use ttft = total.
    # 5. Read tokens from final.usage.input_tokens / final.usage.output_tokens,
    #    price them with cost_usd, and return the joined text and a CallRecord
    #    (include final.stop_reason).
    raise NotImplementedError


def call_claude(
    client: Any,
    model: str,
    prompt: str,
    max_tokens: int = 4096,
    effort: str | None = None,
    on_text: Callable[[str], None] = lambda _t: None,
) -> tuple[str, CallRecord]:
    """Stream one reply from a real client (anthropic.Anthropic()). Provided: no TODO here."""
    kwargs: dict[str, Any] = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    if effort is not None:
        kwargs["output_config"] = {"effort": effort}
    return timed_stream(lambda: client.messages.stream(**kwargs), model=model, on_text=on_text)

"""Tiny, dependency-free helpers used across recipes (and unit-tested)."""
from __future__ import annotations

# Price per 1M tokens (USD), (input, output). Source: Claude API model table.
PRICES = {
    "claude-fable-5": (10.0, 50.0),
    "claude-opus-4-8": (5.0, 25.0),
    "claude-opus-4-7": (5.0, 25.0),
    "claude-sonnet-4-6": (3.0, 15.0),
    "claude-haiku-4-5": (1.0, 5.0),
}


def estimate_cost(input_tokens: int, output_tokens: int, model: str = "claude-opus-4-8") -> float:
    """Estimate USD cost of one request from token counts (ignores cache/batch discounts)."""
    if model not in PRICES:
        raise ValueError(f"unknown model: {model}")
    in_price, out_price = PRICES[model]
    return round(input_tokens / 1_000_000 * in_price + output_tokens / 1_000_000 * out_price, 6)


def backoff_delay(attempt: int, base: float = 1.0, cap: float = 60.0) -> float:
    """Exponential backoff delay (seconds) for retry attempt N (0-indexed), capped."""
    if attempt < 0:
        raise ValueError("attempt must be >= 0")
    return min(base * (2 ** attempt), cap)

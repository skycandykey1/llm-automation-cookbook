"""Recipe: handle Anthropic rate limits (429) with exponential backoff.

Keyword: handle anthropic rate limit 429 retry python

The SDK already auto-retries 429/5xx; this explicit loop is for when you want full
control over the backoff schedule.
"""
import time

import anthropic

client = anthropic.Anthropic()


def call_with_retry(max_retries: int = 5, base: float = 1.0, cap: float = 60.0):
    for attempt in range(max_retries):
        try:
            return client.messages.create(
                model="claude-opus-4-8",
                max_tokens=256,
                messages=[{"role": "user", "content": "ping"}],
            )
        except (anthropic.RateLimitError, anthropic.InternalServerError):
            if attempt == max_retries - 1:
                raise
            delay = min(base * (2 ** attempt), cap)
            print(f"transient error — retry {attempt + 1} in {delay}s")
            time.sleep(delay)


resp = call_with_retry()
print(next(b.text for b in resp.content if b.type == "text"))

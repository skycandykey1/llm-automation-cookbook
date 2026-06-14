"""Recipe: count tokens with the Claude API (the accurate, model-specific way).

Keyword: count tokens claude api python

Use the count_tokens endpoint, not third-party tokenizers — they mis-count for Claude.
"""
import anthropic

client = anthropic.Anthropic()

resp = client.messages.count_tokens(
    model="claude-opus-4-8",
    messages=[{"role": "user", "content": "How many tokens is this sentence?"}],
)

print("input_tokens:", resp.input_tokens)
# Rough input cost at Opus 4.8 input price ($5 / 1M tokens):
print("est. input cost $:", round(resp.input_tokens / 1_000_000 * 5.0, 6))

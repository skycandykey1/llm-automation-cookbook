"""Recipe: steer Claude with a system prompt.

Keyword: claude api system prompt example python
"""
import anthropic

client = anthropic.Anthropic()

resp = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=1024,
    system="You are a terse assistant. Answer in one sentence, with no preamble.",
    messages=[{"role": "user", "content": "What is the capital of Vietnam?"}],
)

print(next(b.text for b in resp.content if b.type == "text"))

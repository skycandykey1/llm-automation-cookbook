"""Recipe: call the Claude API in Python (a basic message).

Keyword: how to call the claude api in python

    export ANTHROPIC_API_KEY=sk-ant-...
    python recipes/01_basic_message.py
"""
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment

resp = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Say hello in one short sentence."}],
)

print("".join(b.text for b in resp.content if b.type == "text"))

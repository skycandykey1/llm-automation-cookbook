"""Recipe: adaptive thinking + effort with Claude Opus 4.8.

Keyword: claude adaptive thinking effort python example

Opus 4.8 uses adaptive thinking (no token budget to tune). `display: "summarized"`
makes the thinking text visible; `effort` controls depth/cost.
"""
import anthropic

client = anthropic.Anthropic()

resp = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=4096,
    thinking={"type": "adaptive", "display": "summarized"},
    output_config={"effort": "high"},
    messages=[{
        "role": "user",
        "content": "A train covers 60 km in 45 minutes. What is its speed in km/h? Reason it through.",
    }],
)

for block in resp.content:
    if block.type == "thinking":
        print("[thinking]", block.thinking)
    elif block.type == "text":
        print("[answer]", block.text)

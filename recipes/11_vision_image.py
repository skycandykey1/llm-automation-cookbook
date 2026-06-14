"""Recipe: analyze an image with Claude (vision).

Keyword: claude api analyze image python vision

Put any PNG at ./image.png next to this script before running.
"""
import base64

import anthropic

client = anthropic.Anthropic()

with open("image.png", "rb") as f:
    data = base64.standard_b64encode(f.read()).decode("utf-8")

resp = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": [
            {"type": "image",
             "source": {"type": "base64", "media_type": "image/png", "data": data}},
            {"type": "text", "text": "What is in this image? Describe it briefly."},
        ],
    }],
)

print(next(b.text for b in resp.content if b.type == "text"))

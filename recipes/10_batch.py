"""Recipe: process many prompts cheaply with the Message Batches API (50% off).

Keyword: anthropic message batches api python example
"""
import time

import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

client = anthropic.Anthropic()

prompts = ["Define API in one line.", "Define SDK in one line.", "Define LLM in one line."]

batch = client.messages.batches.create(requests=[
    Request(
        custom_id=f"q-{i}",
        params=MessageCreateParamsNonStreaming(
            model="claude-haiku-4-5",
            max_tokens=64,
            messages=[{"role": "user", "content": p}],
        ),
    )
    for i, p in enumerate(prompts)
])

while client.messages.batches.retrieve(batch.id).processing_status != "ended":
    time.sleep(10)

for r in client.messages.batches.results(batch.id):
    if r.result.type == "succeeded":
        text = next(b.text for b in r.result.message.content if b.type == "text")
        print(r.custom_id, "->", text.strip()[:60])

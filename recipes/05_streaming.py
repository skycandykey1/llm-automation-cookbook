"""Recipe: stream a Claude response token-by-token.

Keyword: stream claude api response python
"""
import anthropic

client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-4-8",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Write a haiku about the sea."}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    print()

    final = stream.get_final_message()
    print(f"\n[tokens out: {final.usage.output_tokens}]")

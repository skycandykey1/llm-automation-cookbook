"""Recipe: prompt caching to cut cost on a repeated large context.

Keyword: anthropic prompt caching python example

Put stable, large context behind a cache_control breakpoint. The second request
with the same prefix reads from cache (~0.1x cost). Watch usage to confirm.
"""
import anthropic

client = anthropic.Anthropic()

# A large, STABLE document (must exceed the model's min cacheable prefix to cache).
big_context = "You are an expert on the following document.\n" + ("lorem ipsum " * 800)

for question in ["Summarize it in one line.", "List 3 key points."]:
    resp = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=256,
        system=[{"type": "text", "text": big_context, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = resp.usage
    print(f"cache_write={u.cache_creation_input_tokens} cache_read={u.cache_read_input_tokens}")

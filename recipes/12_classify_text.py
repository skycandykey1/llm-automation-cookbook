"""Recipe: fast, cheap text classification with Claude Haiku.

Keyword: text classification with claude haiku python
"""
import anthropic

client = anthropic.Anthropic()


def classify(text: str) -> str:
    resp = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=8,
        system="Classify the sentiment as exactly one word: positive, negative, or neutral.",
        messages=[{"role": "user", "content": text}],
    )
    return next(b.text for b in resp.content if b.type == "text").strip().lower()


for sentence in ["I love this!", "This is terrible.", "It's fine, I guess."]:
    print(f"{classify(sentence):>8}  <-  {sentence}")

"""Recipe: extract structured JSON from Claude with a Pydantic schema.

Keyword: extract structured data json from claude with pydantic

`messages.parse` validates the response against your model and returns a typed object.
"""
from typing import List

import anthropic
from pydantic import BaseModel


class Contact(BaseModel):
    name: str
    email: str
    interests: List[str]


client = anthropic.Anthropic()

resp = client.messages.parse(
    model="claude-opus-4-8",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": "Extract the contact: Jane Doe (jane@co.com), interested in APIs and SDKs.",
    }],
    output_format=Contact,
)

contact = resp.parsed_output
print(contact.name, "|", contact.email, "|", contact.interests)

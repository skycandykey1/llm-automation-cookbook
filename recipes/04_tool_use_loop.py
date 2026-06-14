"""Recipe: tool use (function calling) with a minimal agentic loop.

Keyword: claude tool use function calling example python

The loop: call the model -> if it asked for a tool, run it and feed the result
back -> repeat until it stops.
"""
import anthropic

client = anthropic.Anthropic()

TOOLS = [{
    "name": "get_weather",
    "description": "Get the current weather for a city.",
    "input_schema": {
        "type": "object",
        "properties": {"city": {"type": "string", "description": "City name"}},
        "required": ["city"],
    },
}]


def get_weather(city: str) -> str:
    return f"It's 31C and sunny in {city}."


messages = [{"role": "user", "content": "What's the weather in Hanoi?"}]
while True:
    resp = client.messages.create(
        model="claude-opus-4-8", max_tokens=1024, tools=TOOLS, messages=messages
    )
    messages.append({"role": "assistant", "content": resp.content})
    if resp.stop_reason != "tool_use":
        break
    results = []
    for block in resp.content:
        if block.type == "tool_use":
            output = get_weather(**block.input)
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": output})
    messages.append({"role": "user", "content": results})

print(next(b.text for b in resp.content if b.type == "text"))

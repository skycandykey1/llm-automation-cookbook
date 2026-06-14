# LLM Automation Cookbook — copy-paste Claude (Anthropic) recipes in Python

[![tests](https://github.com/skycandykey1/llm-automation-cookbook/actions/workflows/ci.yml/badge.svg)](https://github.com/skycandykey1/llm-automation-cookbook/actions)
[![python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Short, **self-contained, copy-paste recipes** for automating real work with the Claude (Anthropic)
API in Python. Every recipe is one file you can drop into your project — structured output, tool use,
streaming, prompt caching, batching, retries, vision, and more. All recipes are linted in CI to use
current models and avoid deprecated parameters.

> Each file is standalone. Copy the one you need, set `ANTHROPIC_API_KEY`, run it.

## Recipes

| # | Recipe | What it shows |
|---|--------|---------------|
| 01 | [Call the Claude API in Python](recipes/01_basic_message.py) | The minimal request/response |
| 02 | [Use a system prompt](recipes/02_system_prompt.py) | Steer tone and format |
| 03 | [Extract structured JSON with Pydantic](recipes/03_structured_output_pydantic.py) | `messages.parse` → typed object |
| 04 | [Tool use / function calling loop](recipes/04_tool_use_loop.py) | The agentic tool-use loop |
| 05 | [Stream a response](recipes/05_streaming.py) | Token-by-token output |
| 06 | [Adaptive thinking + effort](recipes/06_adaptive_thinking.py) | Opus 4.8 reasoning controls |
| 07 | [Prompt caching](recipes/07_prompt_caching.py) | Cut cost on repeated context |
| 08 | [Count tokens accurately](recipes/08_token_counting.py) | `count_tokens`, not tiktoken |
| 09 | [Retry on rate limits (429)](recipes/09_retry_backoff.py) | Exponential backoff |
| 10 | [Batch many prompts (50% off)](recipes/10_batch.py) | Message Batches API |
| 11 | [Analyze an image (vision)](recipes/11_vision_image.py) | Image input |
| 12 | [Fast text classification with Haiku](recipes/12_classify_text.py) | Cheap, single-word labels |

## Run a recipe

```bash
git clone https://github.com/skycandykey1/llm-automation-cookbook
cd llm-automation-cookbook
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...        # Windows: setx ANTHROPIC_API_KEY ...
python recipes/01_basic_message.py
```

## Bonus: tested helpers

[`cookbook/utils.py`](cookbook/utils.py) ships two small, unit-tested helpers you can reuse:

- `estimate_cost(input_tokens, output_tokens, model)` — USD cost from token counts
- `backoff_delay(attempt)` — exponential backoff schedule for retries

## Tests

Everything is verified **offline** — no API key, no network:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

- `test_utils.py` — unit tests for the helpers
- `test_recipes_lint.py` — lints **every** recipe: approved model id, imports the SDK, has a docstring, and uses no deprecated params (`temperature`, `budget_tokens`, ...) or non-Anthropic libraries

## License

MIT — see [LICENSE](LICENSE).

---

> 💼 **Built by `skycandykey1` — available for AI agent & automation contract work.**
> I build agents, MCP servers, and LLM automation. → `skycandykey456@gmail.com` · `https://github.com/skycandykey1`

<!-- After publishing (SEO):
     About: "Copy-paste Claude (Anthropic) API recipes in Python — structured output, tool use, caching, batching"
     Topics (≥5): llm, anthropic, claude, python, ai-automation, prompt-engineering, tool-use, cookbook
     Add a social preview image. Pin alongside ai-agent-starter and mcp-sqlite-server.
     Add new recipes over time — each new file = a new long-tail keyword the lint test keeps correct. -->

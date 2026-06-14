"""Lint every recipe for correctness — offline, no API key.

This keeps the cookbook honest as it grows: every recipe must use an approved
current model id, import the SDK, have a docstring, and avoid deprecated params
or non-Anthropic libraries.
"""
import ast
import glob
import os

RECIPES_DIR = os.path.join(os.path.dirname(__file__), "..", "recipes")

APPROVED_MODELS = [
    "claude-opus-4-8",
    "claude-opus-4-7",
    "claude-sonnet-4-6",
    "claude-haiku-4-5",
    "claude-fable-5",
]

# Substrings that must never appear in a recipe (deprecated params / wrong provider / retired ids).
BANNED = [
    "import tiktoken",
    "import openai",
    "from openai",
    "langchain",
    "gpt-4",
    "gpt-5",
    "claude-3-5-sonnet",
    "claude-3-7-sonnet",
    "temperature=",
    "top_p=",
    "top_k=",
    "budget_tokens=",
]


def _recipe_files():
    return sorted(glob.glob(os.path.join(RECIPES_DIR, "*.py")))


def _read(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def test_recipes_exist():
    assert len(_recipe_files()) >= 10


def test_every_recipe_has_a_docstring():
    for f in _recipe_files():
        assert ast.get_docstring(ast.parse(_read(f))), f"missing module docstring: {f}"


def test_every_recipe_imports_anthropic():
    for f in _recipe_files():
        assert "import anthropic" in _read(f), f"recipe does not import anthropic: {f}"


def test_every_recipe_uses_an_approved_model():
    for f in _recipe_files():
        src = _read(f)
        assert any(m in src for m in APPROVED_MODELS), f"no approved model id in {f}"


def test_no_banned_patterns():
    for f in _recipe_files():
        low = _read(f).lower()
        for bad in BANNED:
            assert bad not in low, f"{os.path.basename(f)} contains banned pattern: {bad!r}"

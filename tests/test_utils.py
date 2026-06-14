"""Offline tests for the shared helpers — no API key needed."""
from cookbook.utils import backoff_delay, estimate_cost


def test_estimate_cost_opus():
    # 1M input @ $5 + 1M output @ $25 = $30
    assert estimate_cost(1_000_000, 1_000_000, "claude-opus-4-8") == 30.0


def test_estimate_cost_haiku_input_only():
    assert estimate_cost(1_000_000, 0, "claude-haiku-4-5") == 1.0


def test_estimate_cost_unknown_model_errors():
    try:
        estimate_cost(1, 1, "some-other-model")
        assert False, "should have raised"
    except ValueError:
        pass


def test_backoff_grows_then_caps():
    assert backoff_delay(0) == 1.0
    assert backoff_delay(1) == 2.0
    assert backoff_delay(3) == 8.0
    assert backoff_delay(10, cap=60) == 60.0


def test_backoff_rejects_negative_attempt():
    try:
        backoff_delay(-1)
        assert False, "should have raised"
    except ValueError:
        pass

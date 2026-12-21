import pytest

from src.app import greet


def test_greet_returns_message():
    assert greet("Alex") == "Hello, Alex!"


def test_greet_removes_extra_spaces():
    assert greet("  Alex  ") == "Hello, Alex!"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError):
        greet("   ")

"""Unit tests for individual checks."""

import pytest
from checks.not_empty import run as not_empty
from checks.min_length import run as min_length
from checks.no_spaces import run as no_spaces


# ── not_empty ─────────────────────────────────────────────────────────────────

def test_not_empty_passes():
    assert not_empty("hello")["passed"] is True

def test_not_empty_fails_on_empty_string():
    assert not_empty("")["passed"] is False

def test_not_empty_fails_on_whitespace_only():
    assert not_empty("   ")["passed"] is False


# ── min_length ────────────────────────────────────────────────────────────────

def test_min_length_passes():
    assert min_length("abc")["passed"] is True

def test_min_length_fails_short():
    assert min_length("ab")["passed"] is False

def test_min_length_long_string():
    assert min_length("hello world")["passed"] is True


# ── no_spaces ─────────────────────────────────────────────────────────────────

def test_no_spaces_passes():
    assert no_spaces("hello")["passed"] is True

def test_no_spaces_fails():
    assert no_spaces("hello world")["passed"] is False

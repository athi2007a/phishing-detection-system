"""Integration tests for the CLI entry point."""

import pytest
from main import main


def test_all_checks_pass():
    exit_code = main(["--target", "hello"])
    assert exit_code == 0


def test_fails_on_empty_target():
    exit_code = main(["--target", "  "])
    assert exit_code == 1


def test_specific_checks():
    exit_code = main(["--target", "hi", "--checks", "not_empty"])
    assert exit_code == 0


def test_unknown_check_fails():
    exit_code = main(["--target", "hello", "--checks", "nonexistent"])
    assert exit_code == 1


def test_no_spaces_check_fails():
    exit_code = main(["--target", "hello world", "--checks", "no_spaces"])
    assert exit_code == 1

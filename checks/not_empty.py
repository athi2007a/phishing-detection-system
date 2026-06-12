"""Check: target must not be empty."""

NAME = "not_empty"


def run(target):
    passed = bool(target and target.strip())
    return {
        "name": NAME,
        "passed": passed,
        "message": "Target is not empty." if passed else "Target is empty or whitespace only.",
    }

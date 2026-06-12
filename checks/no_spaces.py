"""Check: target must contain no spaces."""

NAME = "no_spaces"


def run(target):
    passed = " " not in target
    return {
        "name": NAME,
        "passed": passed,
        "message": "No spaces found." if passed else "Target contains spaces.",
    }

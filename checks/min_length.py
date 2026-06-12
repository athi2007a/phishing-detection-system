"""Check: target must be at least 3 characters long."""

NAME = "min_length"
MIN = 3


def run(target):
    length = len(target.strip())
    passed = length >= MIN
    return {
        "name": NAME,
        "passed": passed,
        "message": "Length OK ({} chars).".format(length) if passed
                   else "Too short: {} chars found, need at least {}.".format(length, MIN),
    }

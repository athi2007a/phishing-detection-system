"""
main.py - CLI Validator Tool

Usage:
    python main.py --target <value>
    python main.py --target <value> --checks not_empty,min_length
    python main.py --target <value> --checks all
"""

import argparse
import importlib
import sys
from pathlib import Path


# ── discovery ────────────────────────────────────────────────────────────────

def discover_checks():
    """Return all check module names found in the checks/ package."""
    checks_dir = Path(__file__).parent / "checks"
    names = [
        f.stem
        for f in sorted(checks_dir.glob("*.py"))
        if f.stem != "__init__"
    ]
    return names


# ── runner ───────────────────────────────────────────────────────────────────

def run_checks(target, check_names):
    results = []
    for name in check_names:
        try:
            module = importlib.import_module("checks." + name)
            result = module.run(target)
        except ModuleNotFoundError:
            result = {
                "name": name,
                "passed": False,
                "message": "Check module '{}' not found.".format(name),
            }
        except Exception as exc:
            result = {
                "name": name,
                "passed": False,
                "message": "Error running check: {}".format(exc),
            }
        results.append(result)
    return results


# ── output ───────────────────────────────────────────────────────────────────

def print_line(text):
    sys.stdout.write(text + "\n")
    sys.stdout.flush()


def print_result(result):
    status = "PASS" if result["passed"] else "FAIL"
    line = "  [{status}]  [{name}]  {message}".format(
        status=status,
        name=result["name"],
        message=result["message"],
    )
    print_line(line)


# ── CLI ──────────────────────────────────────────────────────────────────────

def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="validator",
        description="Run modular validation checks on a target string.",
    )
    parser.add_argument(
        "--target", "-t",
        required=True,
        help="The value to validate.",
    )
    parser.add_argument(
        "--checks", "-c",
        default="all",
        help="Comma-separated check names, or 'all' (default: all).",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    if args.checks.strip().lower() == "all":
        check_names = discover_checks()
    else:
        check_names = [c.strip() for c in args.checks.split(",") if c.strip()]

    if not check_names:
        print_line("ERROR: No checks found to run.")
        return 1

    print_line("")
    print_line("=" * 50)
    print_line("  Validator Tool")
    print_line("=" * 50)
    print_line("  Target  : {}".format(args.target))
    print_line("  Checks  : {}".format(", ".join(check_names)))
    print_line("=" * 50)

    results = run_checks(args.target, check_names)

    print_line("")
    for r in results:
        print_result(r)
    print_line("")

    total = len(results)
    passed = sum(1 for r in results if r["passed"])
    failed = total - passed

    print_line("=" * 50)
    print_line("  SUMMARY: {}/{} checks passed".format(passed, total))
    if failed == 0:
        print_line("  STATUS : ALL PASSED")
    else:
        print_line("  STATUS : {} FAILED".format(failed))
    print_line("=" * 50)
    print_line("")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

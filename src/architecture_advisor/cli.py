"""Minimal command-line entry point until the Teams bot or web chat exists."""

from __future__ import annotations

import argparse

from .guardrails import WARNING, looks_like_client_material
from .llm import get_client
from .modes import ReviewSession


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="architecture-advisor")
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("design", help="Mode 1: design a new project (interactive)")
    review = sub.add_parser("review", help="Mode 2: review and scale an existing system")
    review.add_argument("description", help="General description: components, traffic, pain points")
    args = parser.parse_args(argv)

    print(WARNING)
    llm = get_client()
    if args.mode == "review":
        if looks_like_client_material(args.description):
            print("That looks like code or config. " + WARNING)
            return 2
        print(ReviewSession(llm).assess(args.description))
    else:
        print("Design mode interview is not built yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Command-line entry point for the synthetic showcase."""

import argparse
import json
from dataclasses import asdict

from showcase.pipeline import SCENARIOS, evaluate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", nargs="?", choices=SCENARIOS, default="accepted")
    args = parser.parse_args()
    print(json.dumps(asdict(evaluate(SCENARIOS[args.scenario])), indent=2))


if __name__ == "__main__":
    main()

# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Measure the local synthetic evaluator. Results do not describe the product."""

import argparse
import json
import platform
import statistics
import time

from showcase.pipeline import SCENARIOS, evaluate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iterations", type=int, default=10000)
    args = parser.parse_args()
    if args.iterations < 1:
        parser.error("iterations must be positive")
    scenarios = tuple(SCENARIOS.values())
    samples = []
    for index in range(args.iterations):
        start = time.perf_counter_ns()
        evaluate(scenarios[index % len(scenarios)])
        samples.append(time.perf_counter_ns() - start)
    samples.sort()
    report = {
        "measurement": "synthetic evaluator only",
        "python": platform.python_version(),
        "platform": platform.system(),
        "iterations": len(samples),
        "median_ns": int(statistics.median(samples)),
        "p95_ns": samples[(95 * len(samples) + 99) // 100 - 1],
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

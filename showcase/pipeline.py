# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""A small, deterministic illustration. No product code or external services."""

from dataclasses import dataclass
from pathlib import PurePosixPath


@dataclass(frozen=True)
class Scenario:
    title: str
    description: str
    paths: tuple[str, ...]
    checks: tuple[tuple[str, bool], ...]
    author: str = "implementation"
    reviewer: str = "review"


@dataclass(frozen=True)
class Stage:
    name: str
    status: str
    detail: str


@dataclass(frozen=True)
class Result:
    decision: str
    stages: tuple[Stage, ...]


SCENARIOS = {
    "accepted": Scenario(
        "Bounded change",
        "A small documentation change passes all simulated gates.",
        ("docs/guide.md",),
        (("Format check", True), ("Example check", True)),
    ),
    "scope": Scenario(
        "Scope violation",
        "A proposed change touches a path outside the approved scope.",
        ("docs/guide.md", "settings/local.json"),
        (("Format check", True), ("Example check", True)),
    ),
    "validation": Scenario(
        "Validation failure",
        "A simulated example check fails and blocks acceptance.",
        ("docs/guide.md",),
        (("Format check", True), ("Example check", False)),
    ),
    "review": Scenario(
        "Review independence",
        "The same role attempts to author and approve a change.",
        ("docs/guide.md",),
        (("Format check", True), ("Example check", True)),
        author="implementation",
        reviewer="implementation",
    ),
}


def in_scope(path: str) -> bool:
    """Accept only clean relative paths below the synthetic docs directory."""
    if not path or "\\" in path or any(ord(char) < 32 for char in path):
        return False
    parts = path.split("/")
    if any(part in ("", ".", "..") for part in parts):
        return False
    parsed = PurePosixPath(path)
    return not parsed.is_absolute() and len(parts) > 1 and parts[0] == "docs"


def evaluate(scenario: Scenario) -> Result:
    stages = []
    allowed = bool(scenario.paths) and all(in_scope(path) for path in scenario.paths)
    stages.append(Stage("Scope admission", "PASS" if allowed else "FAIL",
                        "All proposed paths are in scope." if allowed else "Missing or out-of-scope paths."))
    valid = allowed and bool(scenario.checks) and all(ok for _, ok in scenario.checks)
    stages.append(Stage("Validation", "SKIP" if not allowed else "PASS" if valid else "FAIL",
                        "Blocked by scope." if not allowed else
                        "All simulated checks passed." if valid else "A check failed or evidence is missing."))
    independent = bool(scenario.author and scenario.reviewer and scenario.author != scenario.reviewer)
    reviewed = valid and independent
    stages.append(Stage("Independent review", "SKIP" if not valid else "PASS" if reviewed else "FAIL",
                        "Blocked by earlier gates." if not valid else
                        "Separate review role confirmed." if reviewed else "Review independence is missing."))
    stages.append(Stage("Acceptance", "PASS" if reviewed else "FAIL",
                        "Evidence supports acceptance." if reviewed else "Acceptance blocked."))
    return Result("ACCEPTED" if reviewed else "BLOCKED", tuple(stages))

# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

import unittest

from showcase.pipeline import SCENARIOS, Scenario, evaluate, in_scope


class PipelineTests(unittest.TestCase):
    def test_accepted(self):
        result = evaluate(SCENARIOS["accepted"])
        self.assertEqual(result.decision, "ACCEPTED")
        self.assertTrue(all(stage.status == "PASS" for stage in result.stages))

    def test_scope_blocks_later_stages(self):
        result = evaluate(SCENARIOS["scope"])
        self.assertEqual(result.decision, "BLOCKED")
        self.assertEqual([s.status for s in result.stages], ["FAIL", "SKIP", "SKIP", "FAIL"])

    def test_failed_validation_blocks_review(self):
        result = evaluate(SCENARIOS["validation"])
        self.assertEqual([s.status for s in result.stages], ["PASS", "FAIL", "SKIP", "FAIL"])

    def test_same_role_cannot_approve(self):
        result = evaluate(SCENARIOS["review"])
        self.assertEqual(result.decision, "BLOCKED")
        self.assertEqual(result.stages[2].status, "FAIL")

    def test_clean_relative_paths(self):
        self.assertTrue(in_scope("docs/nested/guide.md"))
        for path in ("", "docs", "/docs/a", "../docs/a", "docs/../a", "docs//a",
                     "docs/./a", "docs\\a", "docs/a\n", "docs-other/a"):
            with self.subTest(path=path):
                self.assertFalse(in_scope(path))

    def test_empty_evidence_blocks_acceptance(self):
        for scenario in (
            Scenario("Empty paths", "", (), (("check", True),)),
            Scenario("Empty checks", "", ("docs/a",), ()),
            Scenario("Missing reviewer", "", ("docs/a",), (("check", True),), reviewer=""),
        ):
            with self.subTest(scenario=scenario.title):
                self.assertEqual(evaluate(scenario).decision, "BLOCKED")

    def test_all_examples_have_four_stages(self):
        for scenario in SCENARIOS.values():
            self.assertEqual(len(evaluate(scenario).stages), 4)


if __name__ == "__main__":
    unittest.main()

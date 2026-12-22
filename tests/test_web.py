import unittest

from showcase.pipeline import SCENARIOS
from showcase.web import render


class DashboardTests(unittest.TestCase):
    def test_every_scenario_renders(self):
        for key, scenario in SCENARIOS.items():
            with self.subTest(key=key):
                page = render(key)
                self.assertIn(scenario.title, page)
                self.assertEqual(page.count('aria-current="page"'), 1)
                self.assertEqual(page.count('class="stage"'), 4)

    def test_blocked_result_visible(self):
        page = render("scope")
        self.assertIn("BLOCKED", page)
        self.assertIn("Blocked by scope.", page)
        self.assertIn("SKIP", page)

    def test_no_external_assets(self):
        page = render()
        self.assertNotIn("https://", page)
        self.assertNotIn("<script", page)


if __name__ == "__main__":
    unittest.main()

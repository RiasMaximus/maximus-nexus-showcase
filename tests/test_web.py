# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

import http.client
from http.server import ThreadingHTTPServer
import threading
import unittest

from showcase.pipeline import SCENARIOS
from showcase.web import Handler, render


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


class DashboardHTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def status(self, path):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            connection.request("GET", path)
            response = connection.getresponse()
            response.read()
            return response.status
        finally:
            connection.close()

    def test_default_and_known_scenarios(self):
        for path in ("/", "/?scenario=scope"):
            with self.subTest(path=path):
                self.assertEqual(self.status(path), 200)

    def test_invalid_selectors_are_rejected(self):
        for path in ("/?scenario=", "/?scenario=scope&scenario=accepted",
                     "/?scenario=&scenario=accepted", "/?" + "&".join(["x=1"] * 11)):
            with self.subTest(path=path):
                self.assertEqual(self.status(path), 400)

    def test_unknown_scenario_and_path(self):
        for path in ("/?scenario=unknown", "/missing"):
            with self.subTest(path=path):
                self.assertEqual(self.status(path), 404)


if __name__ == "__main__":
    unittest.main()

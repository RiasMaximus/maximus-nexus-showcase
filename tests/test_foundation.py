# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from maximus_automation.manifest import ManifestError, MAX_BYTES, load_manifest, parse_manifest
from maximus_automation.planning import build_plan


def manifest():
    return {
        "schema_version": 1, "id": "release",
        "steps": [
            {"id": "report", "operation": "report.generate", "depends_on": ["hash", "structure"]},
            {"id": "structure", "operation": "files.structure", "depends_on": ["inventory"]},
            {"id": "hash", "operation": "files.hash", "depends_on": ["inventory"]},
            {"id": "inventory", "operation": "files.inventory", "depends_on": []},
        ],
    }


class ManifestTests(unittest.TestCase):
    def test_valid_and_deterministic_layers(self):
        data = manifest()
        expected = (("inventory",), ("hash", "structure"), ("report",))
        self.assertEqual(build_plan(parse_manifest(data)).layers, expected)
        data["steps"].reverse()
        self.assertEqual(build_plan(parse_manifest(data)).layers, expected)

    def test_rejects_unknown_fields_and_version(self):
        for changes in ({"extra": 1}, {"schema_version": True}, {"schema_version": 2}):
            with self.subTest(changes=changes):
                data = manifest()
                data.update(changes)
                with self.assertRaises(ManifestError):
                    parse_manifest(data)

    def test_rejects_duplicate_and_invalid_ids(self):
        for step_id in ("inventory", "../unsafe", "", 7):
            with self.subTest(step_id=step_id):
                data = manifest()
                data["steps"][0]["id"] = step_id
                with self.assertRaises(ManifestError):
                    parse_manifest(data)

    def test_rejects_invalid_operation_and_dependencies(self):
        for field, value in (("operation", "shell: run"), ("depends_on", ["missing"]),
                             ("depends_on", ["hash", "hash"]), ("depends_on", ["report"])):
            with self.subTest(field=field, value=value):
                data = manifest()
                data["steps"][0][field] = value
                with self.assertRaises(ManifestError):
                    parse_manifest(data)

    def test_cycle_is_reported(self):
        data = manifest()
        data["steps"][-1]["depends_on"] = ["report"]
        with self.assertRaisesRegex(ManifestError, "ciclo"):
            build_plan(parse_manifest(data))

    def test_invalid_json_duplicate_keys_and_nonfinite(self):
        for content in (b"{", b'{"id":"a","id":"b"}', b'{"x":NaN}', b"\xff", b"9" * 5000):
            with self.subTest(length=len(content)), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "manifest.json"
                path.write_bytes(content)
                with self.assertRaises(ManifestError):
                    load_manifest(path)

    def test_size_limit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            path.write_bytes(b" " * (MAX_BYTES + 1))
            with self.assertRaisesRegex(ManifestError, "limite"):
                load_manifest(path)

    def test_cli_validate_plan_and_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            path.write_text(json.dumps(manifest()), encoding="utf-8")
            for command, field in (("validate", "valid"), ("plan", "layers")):
                result = subprocess.run([sys.executable, "-m", "maximus_automation", command, str(path)],
                                        capture_output=True, text=True, check=True)
                self.assertIn(field, json.loads(result.stdout))
            path.write_text("{}", encoding="utf-8")
            result = subprocess.run([sys.executable, "-m", "maximus_automation", "validate", str(path)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("error", json.loads(result.stderr))


if __name__ == "__main__":
    unittest.main()

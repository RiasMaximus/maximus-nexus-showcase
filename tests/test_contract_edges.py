# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Boundary, contract and determinism checks for the local planner."""

import itertools
import json
from pathlib import Path
import re
import tempfile
import unittest

from maximus_automation.contracts import ManifestError
from maximus_automation.manifest import MAX_BYTES, MAX_STEPS, load_manifest, parse_manifest
from maximus_automation.planning import build_plan

ROOT = Path(__file__).resolve().parents[1]


def manifest(steps, version=1):
    return {"schema_version": version, "id": "release", "steps": steps}


def step(name, dependencies=()):
    return {"id": name, "operation": "files.check", "depends_on": list(dependencies)}


class ContractEdges(unittest.TestCase):
    def test_schema_patterns_match_runtime_boundaries(self):
        schema = json.loads((ROOT / "schemas/workflow-v1.schema.json").read_text())
        id_pattern = schema["$defs"]["id"]["pattern"]
        operation = schema["$defs"]["step"]["properties"]["operation"]["pattern"]
        for name in ("a", "a" * 64, "a" * 65, "a\n", "A", "a-b", "a_0", "", "é"):
            with self.subTest(name=name):
                expected = bool(re.fullmatch(r"[a-z][a-z0-9_-]{0,63}", name))
                self.assertEqual(bool(re.search(id_pattern, name)), expected)
                value = manifest([step(name)])
                if expected:
                    parse_manifest(value)
                else:
                    with self.assertRaises(ManifestError):
                        parse_manifest(value)
        for name in ("a", "a.b", "a" * 128, "a" * 129, "a\n", "a-b", "a..b", ""):
            with self.subTest(operation=name):
                expected = bool(re.fullmatch(r"[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)*", name)) and len(name) <= 128
                self.assertEqual(bool(re.search(operation, name)) and len(name) <= 128, expected)
                value = manifest([{**step("a"), "operation": name}])
                if expected:
                    parse_manifest(value)
                else:
                    with self.assertRaises(ManifestError):
                        parse_manifest(value)

    def test_numeric_version_follows_json_schema_integer(self):
        self.assertEqual(parse_manifest(manifest([step("a")], 1.0)).schema_version, 1)
        for version in (True, False, "1", 0, 1.1, None):
            with self.subTest(version=version), self.assertRaises(ManifestError):
                parse_manifest(manifest([step("a")], version))

    def test_step_count_limits(self):
        values = [step("s" + str(i)) for i in range(MAX_STEPS + 1)]
        self.assertEqual(len(parse_manifest(manifest(values[:-1])).steps), MAX_STEPS)
        for steps in ([], values):
            with self.assertRaises(ManifestError):
                parse_manifest(manifest(steps))

    def test_file_size_boundary_and_json_errors(self):
        valid = json.dumps(manifest([step("a")])).encode()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.json"
            path.write_bytes(valid + b" " * (MAX_BYTES - len(valid)))
            self.assertEqual(load_manifest(path).id, "release")
            path.write_bytes(path.read_bytes() + b" ")
            with self.assertRaises(ManifestError):
                load_manifest(path)
            for data in (b"\xff", b'{"id":1,"id":2}', b'{"n":NaN}', b"[", b"[" * 2000):
                path.write_bytes(data)
                with self.subTest(data=data[:12]), self.assertRaises(ManifestError):
                    load_manifest(path)

    def test_semantic_errors_and_cycles(self):
        invalid = ([step("a"), step("a")], [step("a", ["missing"])],
                   [step("a", ["a"])], [step("a", ["b", "b"]), step("b")])
        for steps in invalid:
            with self.assertRaises(ManifestError):
                parse_manifest(manifest(steps))
        graph = parse_manifest(manifest([step("a", ["b"]), step("b", ["a"])]))
        with self.assertRaises(ManifestError):
            build_plan(graph)

    def test_all_input_orders_produce_identical_layers(self):
        values = [step("a"), step("b"), step("c", ["b", "a"]), step("d", ["c"])]
        for permutation in itertools.permutations(values):
            result = build_plan(parse_manifest(manifest(list(permutation))))
            self.assertEqual(result.layers, (("a", "b"), ("c",), ("d",)))


if __name__ == "__main__":
    unittest.main()

# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Configuration backup integrity and safe restoration."""

import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from scripts.config_backup import FILES, MANIFEST, backup, restore

ROOT = Path(__file__).resolve().parents[1]


class ConfigBackupTests(unittest.TestCase):
    def test_round_trip_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive, destination = root / "backup.zip", root / "restored"
            backup(ROOT, archive)
            with self.assertRaises(FileExistsError):
                backup(ROOT, archive)
            restore(archive, destination)
            for name in FILES:
                self.assertEqual((ROOT / name).read_bytes(), (destination / name).read_bytes())
            with self.assertRaises(FileExistsError):
                restore(archive, destination)

    def test_tampered_and_unexpected_members_are_rejected_before_writing(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            good, bad = root / "good.zip", root / "bad.zip"
            backup(ROOT, good)
            with zipfile.ZipFile(good) as source:
                contents = {name: source.read(name) for name in source.namelist()}
            for variant in ("tamper", "traversal", "duplicate"):
                with zipfile.ZipFile(bad, "w") as output:
                    for name, data in contents.items():
                        if variant == "tamper" and name == FILES[0]:
                            data += b"changed"
                        output.writestr(name, data)
                    if variant == "traversal":
                        output.writestr("../outside", b"x")
                    if variant == "duplicate":
                        output.writestr("extra", b"x")
                dest = root / variant
                with self.subTest(variant=variant), self.assertRaises(ValueError):
                    restore(bad, dest)
                self.assertFalse(dest.exists())

    def test_invalid_manifest_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "invalid.zip"
            with zipfile.ZipFile(archive, "w") as output:
                for name in FILES:
                    output.writestr(name, b"x")
                output.writestr(MANIFEST, json.dumps({}))
            with self.assertRaises(ValueError):
                restore(archive, root / "restored")
            self.assertFalse((root / "restored").exists())


if __name__ == "__main__":
    unittest.main()

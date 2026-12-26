# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Verificações locais sem dependências de teste externas."""

from pathlib import Path
import subprocess
import sys


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    for folder in ("maximus_automation", "scripts", "tests"):
        for path in sorted((root / folder).rglob("*.py")):
            content = path.read_text(encoding="utf-8")
            if not content.endswith("\n") or any(line.rstrip() != line for line in content.splitlines()):
                print(f"Formato inválido em {path.relative_to(root)}", file=sys.stderr)
                return 1
            try:
                compile(content, str(path.relative_to(root)), "exec")
            except SyntaxError as error:
                print(error, file=sys.stderr)
                return 1
    return subprocess.call([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], cwd=root)


if __name__ == "__main__":
    raise SystemExit(main())

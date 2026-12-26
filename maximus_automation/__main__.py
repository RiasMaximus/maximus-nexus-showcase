# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Validação e planejamento local de manifestos."""

import argparse
import json
from pathlib import Path
import sys

from maximus_automation.manifest import ManifestError, load_manifest
from maximus_automation.planning import build_plan


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "plan"):
        command = commands.add_parser(name)
        command.add_argument("manifest", type=Path)
    args = parser.parse_args(argv)
    try:
        workflow = load_manifest(args.manifest)
        plan = build_plan(workflow)
    except (ManifestError, OSError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    result = {"schema_version": workflow.schema_version, "workflow_id": workflow.id}
    if args.command == "validate":
        result["valid"] = True
    else:
        result["layers"] = plan.layers
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Backup and restore the project's explicitly listed configuration files."""

import argparse
import hashlib
import json
from pathlib import Path
import stat
import sys
import zipfile

FILES = (
    "pyproject.toml",
    "requirements-build.txt",
    "schemas/workflow-v1.schema.json",
    "examples/release_check.json",
)
MANIFEST = "manifest.json"
MAX_FILE = 5 * 1024 * 1024


def digest(data):
    return hashlib.sha256(data).hexdigest()


def backup(root, archive):
    root = root.resolve(strict=True)
    contents = {}
    for name in FILES:
        path = root / name
        if path.resolve(strict=True) != path or not path.is_file():
            raise ValueError("Configuração deve ser um arquivo regular sem links.")
        with path.open("rb") as stream:
            data = stream.read(MAX_FILE + 1)
        if len(data) > MAX_FILE:
            raise ValueError("Configuração excede o limite de tamanho.")
        contents[name] = data
    manifest = {name: digest(data) for name, data in contents.items()}
    with archive.open("xb") as output, zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as target:
        for name, data in contents.items():
            target.writestr(name, data)
        target.writestr(MANIFEST, json.dumps(manifest, sort_keys=True).encode("utf-8"))


def restore(archive, destination):
    contents = {}
    with zipfile.ZipFile(archive) as source:
        infos = source.infolist()
        expected = set(FILES) | {MANIFEST}
        if len(infos) != len(expected) or {info.filename for info in infos} != expected:
            raise ValueError("O arquivo contém entradas ausentes, repetidas ou inesperadas.")
        for info in infos:
            if info.file_size > MAX_FILE or info.flag_bits & 1 or stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError("Entrada de arquivo não permitida.")
            with source.open(info) as stream:
                data = stream.read(MAX_FILE + 1)
            if len(data) > MAX_FILE:
                raise ValueError("Entrada excede o limite de tamanho.")
            contents[info.filename] = data
    try:
        manifest = json.loads(contents.pop(MANIFEST).decode("utf-8"))
    except (UnicodeError, ValueError) as error:
        raise ValueError("Manifesto de backup inválido.") from error
    if manifest != {name: digest(data) for name, data in contents.items()}:
        raise ValueError("Hashes do backup não correspondem ao manifesto.")
    destination.mkdir()  # Existing destinations are never overwritten.
    for name, data in contents.items():
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as output:
            output.write(data)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("backup")
    create.add_argument("--root", type=Path, required=True)
    create.add_argument("--archive", type=Path, required=True)
    extract = commands.add_parser("restore")
    extract.add_argument("--archive", type=Path, required=True)
    extract.add_argument("--destination", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "backup":
            backup(args.root, args.archive)
        else:
            restore(args.archive, args.destination)
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as error:
        print(str(error), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

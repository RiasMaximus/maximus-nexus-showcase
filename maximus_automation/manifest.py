# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Leitura e validação estrita de manifestos locais."""

import json
from pathlib import Path
import re
from typing import Any

from maximus_automation.contracts import ManifestError, Step, Workflow

MAX_BYTES = 1_048_576
MAX_STEPS = 256
IDENTIFIER = re.compile(r"[a-z][a-z0-9_-]{0,63}\Z")
OPERATION = re.compile(r"[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)*\Z")


def _object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ManifestError("Chave JSON repetida.")
        result[key] = value
    return result


def _constant(value: str) -> None:
    raise ManifestError("Constantes numéricas não finitas não são aceitas.")


def _fields(value: Any, expected: set[str], location: str) -> None:
    if not isinstance(value, dict) or set(value) != expected:
        raise ManifestError(f"{location} deve conter exatamente os campos {', '.join(sorted(expected))}.")


def _identifier(value: Any, location: str) -> str:
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ManifestError(f"{location} deve ser um identificador válido.")
    return value


def parse_manifest(value: Any) -> Workflow:
    _fields(value, {"schema_version", "id", "steps"}, "Manifesto")
    if type(value["schema_version"]) not in (int, float) or value["schema_version"] != 1:
        raise ManifestError("schema_version deve ser 1.")
    workflow_id = _identifier(value["id"], "id")
    raw_steps = value["steps"]
    if not isinstance(raw_steps, list) or not 1 <= len(raw_steps) <= MAX_STEPS:
        raise ManifestError(f"steps deve conter de 1 a {MAX_STEPS} etapas.")
    steps = []
    ids = set()
    for index, raw in enumerate(raw_steps, 1):
        _fields(raw, {"id", "operation", "depends_on"}, f"Etapa {index}")
        step_id = _identifier(raw["id"], f"id da etapa {index}")
        if step_id in ids:
            raise ManifestError(f"Etapa repetida: {step_id}.")
        ids.add(step_id)
        operation = raw["operation"]
        if not isinstance(operation, str) or len(operation) > 128 or not OPERATION.fullmatch(operation):
            raise ManifestError(f"operation inválida na etapa {step_id}.")
        deps = raw["depends_on"]
        if not isinstance(deps, list) or len(deps) > MAX_STEPS:
            raise ManifestError(f"depends_on inválido na etapa {step_id}.")
        deps = tuple(_identifier(dep, f"Dependência de {step_id}") for dep in deps)
        if len(set(deps)) != len(deps) or step_id in deps:
            raise ManifestError(f"Dependência repetida ou própria em {step_id}.")
        steps.append(Step(step_id, operation, deps))
    for step in steps:
        missing = sorted(set(step.depends_on) - ids)
        if missing:
            raise ManifestError(f"Dependência desconhecida em {step.id}: {', '.join(missing)}.")
    return Workflow(workflow_id, tuple(steps))


def load_manifest(path: Path) -> Workflow:
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ManifestError("O manifesto excede o limite de 1 MiB.")
    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=_object, parse_constant=_constant)
    except ManifestError:
        raise
    except (UnicodeDecodeError, ValueError, RecursionError) as error:
        raise ManifestError("O arquivo deve conter JSON UTF-8 válido.") from error
    return parse_manifest(value)

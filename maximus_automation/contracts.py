# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Contratos imutáveis do manifesto e do plano estático."""

from dataclasses import dataclass


class ManifestError(ValueError):
    """O manifesto não atende ao contrato de entrada."""


@dataclass(frozen=True)
class Step:
    id: str
    operation: str
    depends_on: tuple[str, ...]


@dataclass(frozen=True)
class Workflow:
    id: str
    steps: tuple[Step, ...]
    schema_version: int = 1


@dataclass(frozen=True)
class Plan:
    workflow_id: str
    layers: tuple[tuple[str, ...], ...]

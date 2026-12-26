# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Ordenação determinística de um grafo validado de dependências."""

from maximus_automation.contracts import ManifestError, Plan, Workflow


def build_plan(workflow: Workflow) -> Plan:
    """Agrupa etapas prontas em camadas. Não executa operações."""
    remaining = {step.id: len(step.depends_on) for step in workflow.steps}
    children = {step.id: [] for step in workflow.steps}
    for step in workflow.steps:
        for parent in step.depends_on:
            children[parent].append(step.id)
    ready = sorted(step_id for step_id, count in remaining.items() if count == 0)
    layers = []
    visited = 0
    while ready:
        layers.append(tuple(ready))
        visited += len(ready)
        next_ready = []
        for step_id in ready:
            for child in children[step_id]:
                remaining[child] -= 1
                if remaining[child] == 0:
                    next_ready.append(child)
        ready = sorted(next_ready)
    if visited != len(workflow.steps):
        blocked = sorted(step_id for step_id, count in remaining.items() if count > 0)
        raise ManifestError(f"Um ciclo impede o planejamento de {', '.join(blocked)}.")
    return Plan(workflow.id, tuple(layers))

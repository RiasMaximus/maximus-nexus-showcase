<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# ADR 0001 — Fundação declarativa

## Estado

Proposta implementada na versão candidata.

## Contexto

Uma ordem de execução deve ser revisável antes de conectar processos reais. A primeira entrega precisa funcionar localmente com poucas dependências.

## Decisão

Usar JSON versionado, contratos imutáveis em Python e ordenação topológica em camadas. A CLI valida o grafo e apresenta o plano. Os identificadores de operação permanecem declarativos.

## Consequências

A saída é determinística e os erros podem ser detectados antes da execução. A versão atual não executa etapas nem persiste resultados. Mudanças incompatíveis exigem nova versão de contrato.

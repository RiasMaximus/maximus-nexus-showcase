<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# ADR 0002 — Persistência local proposta

## Estado

Proposta para avaliação.

## Contexto

Histórico e retomada exigirão gravações consistentes e uma forma simples de operar em máquina única.

## Decisão proposta

Avaliar SQLite com migrações versionadas. Gravar estado e evento na mesma transação. Referenciar artefatos por hash e reconciliar efeitos de arquivos após falhas.

## Consequências

A primeira versão poderá operar sem serviço de banco separado. Concorrência, migrações e restauração precisam de testes antes da adoção. A transação do banco não cobre operações externas.

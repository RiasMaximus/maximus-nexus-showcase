<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# Mapa de dependências

O diagrama distingue os componentes existentes dos candidatos. Uma seta indica que o componente de origem usa a interface do destino.

![Dependências previstas](diagrams/dependencies.svg)

Fonte editável em [dependencies.mmd](diagrams/dependencies.mmd).

## Regras de dependência

- A CLI usa contratos, validação e planejamento.
- O planejamento recebe um fluxo validado e produz camadas de identificadores.
- O motor futuro depende de interfaces de políticas, processos e persistência.
- Recuperação depende do histórico e da verificação de efeitos.
- Eventos e observabilidade recebem registros estruturados.
- Backup usa a API do banco e o inventário de artefatos.
- O painel consulta interfaces de leitura.

## Restrições

Contratos não importam adaptadores. Os componentes planejados não fazem parte da distribuição executável atual. O grafo de dependências entre módulos deverá permanecer acíclico. A criação de bibliotecas separadas dependerá de consumidores e de uma decisão de distribuição.

<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# Catálogo de módulos

O estado indica o que existe nesta versão. Os módulos candidatos dependem de demanda e validação de seus contratos.

| Módulo | Estado | Responsabilidade | Primeiro consumidor |
|---|---|---|---|
| Contratos | Implementado | Tipos imutáveis de etapa, fluxo e plano | CLI e validador |
| Validação de manifesto | Implementado | Verificar JSON, campos, limites e referências | CLI |
| Planejamento | Implementado | Ordenar um grafo validado em camadas | CLI |
| Workflow Engine | Planejado | Estados, execução, falhas e cancelamento | Fluxo de verificação de arquivos |
| Process Manager | Planejado | Processos autorizados, tempo e concorrência | Workflow Engine |
| Persistence Engine | Planejado | Histórico transacional e migrações SQLite | Workflow Engine |
| Recovery Engine | Planejado | Checkpoints, idempotência e reconciliação | Workflow Engine |
| Backup Engine | Planejado | Cópias verificáveis e restauração | Persistência e artefatos |
| Policy Engine | Planejado | Regras declarativas e aprovação de operações | Workflow Engine |
| Validation Engine | Planejado | Verificações de arquivos e resultados | Fluxo de verificação de arquivos |
| Artifact Manager | Planejado | Armazenamento, origem e retenção | Validation Engine |
| Event Engine | Planejado | Eventos e consumidores tolerantes a repetição | Histórico e painel |
| Observability Engine | Planejado | Logs, métricas e rastreabilidade | Operadores |
| Dashboard | Planejado para dados reais | Consulta local e gestão autorizada | Operadores |

O painel histórico de cenários sintéticos permanece disponível. A existência desse painel não significa que o Dashboard operacional esteja implementado.

<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# Arquitetura

## Fundação implementada

A CLI lê um manifesto JSON local, valida seu contrato e gera um plano estático. O módulo de planejamento recebe um Workflow produzido pelo validador. As camadas ordenam identificadores para tornar a saída reproduzível.

![Fluxo implementado e fronteiras](diagrams/foundation.svg)

Fonte editável em [foundation.mmd](diagrams/foundation.mmd).

## Contrato do manifesto

A versão 1 exige schema_version igual a 1, id e steps. Cada etapa contém id, operation e depends_on. Os identificadores usam letras minúsculas, números, hífen ou sublinhado e começam com letra. Uma operação usa segmentos separados por ponto. O arquivo tem limite de 1 MiB e até 256 etapas. Campos desconhecidos, chaves repetidas, referências ausentes e ciclos são recusados.

O [schema](../schemas/workflow-v1.schema.json) descreve a estrutura. O validador também verifica referências e ciclos, regras que exigem análise do grafo. Os contratos são experimentais na versão 0.1.

~~~json
{
  "schema_version": 1,
  "id": "release-check",
  "steps": [
    {"id": "inventory", "operation": "files.inventory", "depends_on": []},
    {"id": "report", "operation": "report.generate", "depends_on": ["inventory"]}
  ]
}
~~~

## Evolução proposta

O motor de workflows controlará transições e delegará processos a um gerenciador com limites explícitos. O armazenamento SQLite guardará estados e eventos na mesma transação. Operações de arquivos e processos exigirão reconciliação própria após interrupções. Uma transação no banco não torna efeitos externos atômicos.

Políticas deverão validar o escopo antes de operações reais. Artefatos terão hashes e origem registrada. Backups deverão incluir banco e artefatos referenciados, com restauração verificada em área separada. O painel operacional começará em modo de consulta local.

## Fronteiras

Os contratos públicos carregam dados e resultados. Adaptadores de processos e armazenamento serão implementados quando houver um consumidor. Operações declaradas não são comandos de shell. O planejamento atual não depende de serviços externos nem executa operações.

## Compatibilidade

Mudanças incompatíveis no manifesto exigem nova versão de esquema e estratégia de migração. Antes de publicar bibliotecas separadas, confirmar consumidores, testes e decisão de distribuição.

## Interfaces propostas

As interfaces abaixo orientam a evolução. Seus nomes e formatos ainda precisam de validação com os primeiros consumidores.

| Componente | Entrada e resultado propostos |
|---|---|
| Workflow Engine | Recebe um plano validado e uma política. Produz transições de estado por execução e etapa. |
| Process Manager | Recebe uma operação registrada, parâmetros tipados e limites. Retorna identificador, estado e resultado do processo. |
| Persistence Engine | Recebe alterações de estado e eventos da mesma execução. Grava ambos em uma transação SQLite. |
| Recovery Engine | Recebe um checkpoint e evidências de efeitos. Retorna retomada segura, reconciliação necessária ou bloqueio. |
| Backup Engine | Recebe um inventário consistente do banco e de artefatos. Produz um manifesto de snapshot e verifica a restauração. |
| Policy Engine | Recebe identidade, operação, recursos e parâmetros. Retorna permissão, negação ou necessidade de aprovação. |
| Validation Engine | Recebe critérios e arquivos autorizados. Produz resultados por critério e referências às evidências. |
| Artifact Manager | Recebe conteúdo e metadados de origem. Retorna uma referência por hash e aplica a política de retenção. |
| Event Engine | Recebe eventos versionados. Entrega a consumidores que reconhecem repetições pelo identificador. |
| Observability Engine | Recebe eventos e medidas de duração. Produz logs e métricas com campos mínimos. |
| Dashboard | Consulta histórico e referências por interfaces de leitura. A gestão de processos exige controles adicionais. |

## Execução e falhas futuras

O motor deverá verificar a política antes de cada operação. A execução paralela respeitará dependências concluídas e limites de concorrência. Operações externas precisarão de cancelamento e tempo limite por plataforma. A aprovação de uma operação crítica deverá vincular identidade, parâmetros e prazo.

Cada execução terá identificador próprio. Eventos precisarão de versão, identificador de evento, identificador de execução e sequência local. O conteúdo deverá evitar credenciais e dados desnecessários. Estado, checkpoint e evento poderão compartilhar uma transação no banco. Efeitos em arquivos ou processos exigirão verificação e reconciliação próprias.

Uma operação interrompida poderá ter produzido efeito antes da gravação do checkpoint. A retomada deverá consultar evidências e reconhecer a chave de idempotência quando houver suporte. Estados incertos deverão permanecer bloqueados até reconciliação ou decisão humana.

## Dependências e extensão

Os contratos de dados deverão permanecer independentes de SQLite, de processos e da interface web. O motor receberá implementações das interfaces de política, processos e persistência. Uma operação nova deverá declarar entrada, saída, limites e efeitos antes de ser registrada. O registro não aceitará comandos de shell livres.

O formato de eventos e os esquemas persistidos terão versões próprias. Migrações precisarão de backup e testes de restauração. O mapa de dependências identifica as relações propostas e deve ser revisado quando um consumidor real justificar um módulo.

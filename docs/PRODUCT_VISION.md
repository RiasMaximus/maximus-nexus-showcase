<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# Visão do produto

## Utilidade

O MAXIMUS Showcase organiza a descrição de processos convencionais em manifestos legíveis. A primeira entrega verifica a estrutura e produz uma ordem de execução possível para revisão humana. Ela funciona localmente com dados fornecidos pelo operador.

| Usuário | Necessidade | Entrega atual | Evolução proposta |
|---|---|---|---|
| Desenvolvedor | Entender dependências de uma entrega | Validar e planejar um manifesto | Executar verificações locais autorizadas |
| Equipe de engenharia | Revisar um processo antes de executar | Detectar referências ausentes e ciclos | Consultar histórico e evidências |
| Administrador | Coordenar tarefas convencionais | Inspecionar a ordem declarada | Controlar tempo, cancelamento e recuperação |
| Pequena empresa | Repetir verificações de arquivos | Descrever etapas e dependências | Validar arquivos e gerar relatórios locais |
| Operador | Diagnosticar falhas de processo | Revisar erros de manifesto | Acompanhar estados e tentativas |

## Diferenciais

O contrato é legível em JSON, a ordem do plano é reproduzível e a ferramenta não precisa de serviços de inferência. Os módulos terão interfaces explícitas quando surgirem consumidores reais.

## Limites atuais

O planejamento não executa comandos, não verifica arquivos referenciados por operações e não garante que uma operação exista. Não há persistência, monitoramento, backup, aprovação humana automatizada ou recuperação implementados. A demonstração histórica usa entradas sintéticas.

## Caso de uso inicial

Uma equipe descreve inventário, verificação de hashes e relatório. O validador detecta erros de estrutura e o planejador identifica quais etapas dependem do inventário. A equipe revisa o plano antes de qualquer execução futura.

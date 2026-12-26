<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# Contribuição

## Preparação

Use Python 3.10 ou superior em um ambiente virtual. A instalação e os comandos de uso estão no [README](README.md). A suíte usa unittest.

~~~bash
python scripts/check.py
~~~

## Mudanças

Mantenha a alteração pequena e inclua testes de entradas válidas e inválidas. Preserve o comportamento da demonstração histórica. Para mudanças no contrato, registre a versão do esquema e atualize exemplos e documentação.

Os módulos novos devem depender de contratos e receber adaptadores por interfaces explícitas. Registre decisões relevantes em docs/adr/. Evite incluir dados pessoais, credenciais, arquivos locais ou dependências sem revisão.

## Contribuições externas

As contribuições ao material coberto são recebidas sob MPL-2.0. Confirme que tem autorização para contribuir e identifique material de terceiros antes de enviá-lo. Preserve avisos de licença e de titularidade existentes. Ao distribuir formas executáveis, disponibilize a forma de código-fonte coberta e informe como obtê-la, conforme a seção 3 da MPL. Revise [LICENSE](LICENSE) e [LICENSE_SCOPE.md](LICENSE_SCOPE.md) antes de incorporar material com outros termos.

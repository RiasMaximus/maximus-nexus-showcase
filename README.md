<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# MAXIMUS Showcase

Fundação para automação determinística de processos. A versão candidata permite validar manifestos locais e planejar dependências de etapas. O plano agrupa etapas que podem ficar prontas ao mesmo tempo. Nenhuma operação do manifesto é executada.

## Para quem serve

Desenvolvedores e operadores podem revisar a ordem de uma entrega antes de conectá-la a ferramentas reais. Equipes pequenas podem verificar identificadores, referências e ciclos em um processo declarativo. A execução, a fila, a recuperação e o painel operacional estão no roadmap.

A demonstração histórica foi publicada como vitrine do MAXIMUS NEXUS e conserva essa identificação. O pacote showcase usa cenários sintéticos de controle de mudanças e mantém seu painel local. A fundação de manifestos funciona de forma independente. Qualquer integração futura com o Nexus depende dos direitos e das permissões aplicáveis.

## Requisitos

Python 3.10 ou superior. O validador e a demonstração usam somente a biblioteca padrão. A construção do pacote usa a versão de setuptools registrada em requirements-build.txt.

## Uso a partir do código

~~~bash
python -m maximus_automation validate examples/release_check.json
python -m maximus_automation plan examples/release_check.json
python scripts/check.py
~~~

O comando plan retorna camadas em ordem determinística. Um manifesto inválido retorna código 2 e uma mensagem JSON em stderr. Os nomes de operações são identificadores declarativos. Nenhum executor está conectado.

## Instalação em ambiente virtual

~~~bash
python -m venv .venv
~~~

Ative o ambiente conforme o sistema ou use diretamente o Python em .venv. Com o ambiente ativo, instale a ferramenta de construção e o pacote.

~~~bash
python -m pip install --only-binary=:all: --require-hashes -r requirements-build.txt
python -m pip install --no-build-isolation --no-deps .
maximus-automation validate examples/release_check.json
~~~

A primeira instalação consulta o índice de pacotes configurado. Em ambiente sem rede, prepare um diretório local com o wheel verificado e use --no-index --find-links DIRETORIO na primeira instalação. O pacote não tem dependências de execução externas.

## Demonstração histórica

~~~bash
python -m showcase accepted
python -m showcase scope
python -m showcase validation
python -m showcase review
python -m showcase.web
~~~

Abra http://127.0.0.1:8765 para o painel sintético. A arquitetura e as capturas históricas estão em docs/architecture.svg e evidence/. O benchmark existente mede somente o avaliador sintético.

## Documentação

- [Visão do produto](docs/PRODUCT_VISION.md)
- [Arquitetura](docs/ARCHITECTURE.md)
- [Catálogo de módulos](docs/MODULE_ATLAS.md)
- [Dependências](docs/MODULE_DEPENDENCY_MAP.md)
- [Roadmap](docs/ROADMAP.md)
- [Instalação e manutenção](docs/INSTALL.md)
- [Contribuição](CONTRIBUTING.md)
- [Decisões arquiteturais](docs/adr/0001-foundation.md)

## Estado da distribuição

O código e os materiais identificados em [Escopo da licença](LICENSE_SCOPE.md) são distribuídos sob a Mozilla Public License 2.0 (MPL-2.0). Consulte o texto integral em [LICENSE](LICENSE). Preserve os avisos aplicáveis e disponibilize o código-fonte coberto conforme a licença.

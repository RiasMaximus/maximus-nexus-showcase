<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# Instalação e manutenção

Use Python 3.10 ou superior com venv e pip. Em Linux, instale os componentes venv e pip pelo gerenciador autorizado da distribuição, se ausentes. A aplicação usa a biblioteca padrão. A construção exige o setuptools fixado em requirements-build.txt.

## Instalação

Na raiz de uma cópia do repositório, crie o ambiente e use seu Python diretamente.

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements-build.txt
.venv/bin/python -m pip install --no-build-isolation --no-deps .
.venv/bin/python scripts/check.py
.venv/bin/maximus-automation validate examples/release_check.json
.venv/bin/maximus-automation plan examples/release_check.json
.venv/bin/python -m showcase.web
~~~

No Windows, use `.venv\Scripts\python.exe` e `.venv\Scripts\maximus-automation.exe`. Abra http://127.0.0.1:8765 para a demonstração local. Encerre o servidor com Ctrl+C. A demonstração usa cenários sintéticos e não executa operações do manifesto.

Para instalação offline, obtenha previamente o wheel indicado em requirements-build.txt por um canal autorizado. Use `--no-index --find-links DIRETORIO` no primeiro comando pip e mantenha a verificação de hashes.

## Atualização

Verifique `git status` e preserve mudanças locais antes de atualizar. Com a árvore limpa, execute `git fetch`, revise as alterações e use `git pull --ff-only`. Repita a instalação no ambiente virtual e execute os testes. Uma divergência exige revisão manual.

## Backup e restauração de configurações

O utilitário guarda apenas pyproject.toml, requirements-build.txt, o schema v1 e o exemplo release_check.json. Escolha caminhos novos para o arquivo e para a restauração.

~~~bash
.venv/bin/python scripts/config_backup.py backup --root . --archive BACKUP.zip
.venv/bin/python scripts/config_backup.py restore --archive BACKUP.zip --destination RESTAURACAO_NOVA
~~~

A restauração verifica os hashes e cria uma pasta nova. Revise os arquivos restaurados antes de copiá-los para o projeto. Manifestos próprios e outros arquivos precisam de backup separado. Não inclua credenciais no backup.

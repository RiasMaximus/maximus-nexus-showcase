<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# MAXIMUS Showcase

MAXIMUS Showcase is a foundation for deterministic process automation. It validates local workflow manifests and produces a plan that groups steps into layers by dependency. The planner does not execute any operations in the manifest.

## What it’s for

Developers and operators can use the planner to review the order of work before connecting a workflow to real tools. Small teams can also check identifiers, references, and cycles in a declarative process. Execution, queuing, recovery, and the operational dashboard remain on the roadmap.

The historical demo retains its original MAXIMUS NEXUS branding. The `showcase` package uses synthetic change-control scenarios and runs its dashboard locally. The manifest validator and planner work independently of Nexus. Any future integration with Nexus depends on the applicable rights and permissions.

## Requirements

Python 3.10 or later. The validator and demo use only the standard library. Package builds use the version of setuptools pinned in `requirements-build.txt`.

## Run from source

~~~bash
python -m maximus_automation validate examples/release_check.json
python -m maximus_automation plan examples/release_check.json
python scripts/check.py
~~~

The `plan` command returns layers in a deterministic order. An invalid manifest exits with code 2 and writes a JSON message to stderr. Operation names are declarative identifiers. No executor is connected.

## Install in a virtual environment

~~~bash
python -m venv .venv
~~~

Activate the environment for your shell, or use the Python executable inside `.venv` directly. With the environment active, install the build tool and the package.

~~~bash
python -m pip install --only-binary=:all: --require-hashes -r requirements-build.txt
python -m pip install --no-build-isolation --no-deps .
maximus-automation validate examples/release_check.json
~~~

The first install uses your configured package index. For an offline install, put the verified wheel in a local directory and add `--no-index --find-links /path/to/wheelhouse` to the first pip command. The package has no external runtime dependencies.

## Historical demo

~~~bash
python -m showcase accepted
python -m showcase scope
python -m showcase validation
python -m showcase review
python -m showcase.web
~~~

Open http://127.0.0.1:8765 to view the synthetic dashboard. The [architecture diagram](docs/architecture.svg) and historical screenshots in [evidence/](evidence/) accompany the demo. The included benchmark measures only the synthetic evaluator.

## Documentation

- [Product vision](docs/PRODUCT_VISION.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Module catalog](docs/MODULE_ATLAS.md)
- [Module dependencies](docs/MODULE_DEPENDENCY_MAP.md)
- [Roadmap](docs/ROADMAP.md)
- [Installation and maintenance](docs/INSTALL.md)
- [Contributing](CONTRIBUTING.md)
- [Architecture decisions](docs/adr/0001-foundation.md)

The linked documentation is currently in Portuguese.

## License

The code and materials identified in [License scope](LICENSE_SCOPE.md) are distributed under the Mozilla Public License 2.0 (MPL-2.0). See [LICENSE](LICENSE) for the full terms. Preserve applicable notices and make covered source code available as required by the license.

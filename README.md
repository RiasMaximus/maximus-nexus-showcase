# MAXIMUS NEXUS Showcase

An interview-friendly introduction to a local-first engineering control plane for AI-assisted software delivery.

MAXIMUS NEXUS coordinates bounded engineering work through policy, execution, validation and independent review. This repository contains a standalone, synthetic demonstration of those concepts. The product implementation and production data remain private.

## Explore the demonstration

The dashboard runs locally using Python 3.10 or newer and the standard library.

~~~bash
python -m showcase.web
~~~

Open http://127.0.0.1:8765 and select a scenario. The examples cover acceptance, scope violations, failed validation and review independence.

![Dashboard showing an accepted synthetic change](evidence/dashboard.jpg)

[View the blocked scope scenario](evidence/scope-blocked.jpg)

## Architecture

The conceptual architecture separates control decisions from replaceable execution adapters. Verification supplies evidence for an acceptance or blocked decision.

![Conceptual architecture from objective through control, execution, verification and decision](docs/architecture.svg)

The standalone demo implements a deliberately small subset of this workflow. It evaluates synthetic paths, check outcomes and role labels. It does not run models, modify repositories or verify real reviewer identities.

## Run from the command line

~~~bash
python -m showcase accepted
python -m showcase scope
python -m showcase validation
python -m showcase review
~~~

Each command prints the decision and stage evidence as JSON.

## Tests and benchmarks

~~~bash
python -m unittest discover -s tests -v
python -m showcase.benchmark --iterations 20000
~~~

The included suite contains 10 tests covering gate decisions, path handling and dashboard rendering. The [sample benchmark](evidence/benchmark.json) measures only the local synthetic evaluator across the four scenarios. Timing varies by machine and load. It provides no estimate of model latency or product throughput.

## Repository guide

- **showcase/** contains the independent demonstration and local dashboard.
- **tests/** contains the standard-library test suite.
- **docs/** contains the conceptual architecture diagram.
- **evidence/** contains dashboard captures and a measured benchmark sample.

## Scope

This is a public educational showcase. The examples are purpose-built for this repository and do not include proprietary product source, credentials or customer information. Access to the private product can be arranged separately by its owner.

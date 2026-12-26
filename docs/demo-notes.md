<!--
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
SPDX-License-Identifier: MPL-2.0
-->

# Demonstration notes

## What the examples show

The evaluator first checks that every proposed path is a clean relative path under the synthetic docs directory. It then checks the supplied validation results and requires distinct author and reviewer role labels. Any failed gate blocks acceptance.

The role labels and check results are fixture data. A production system needs trusted execution evidence and authenticated identities to establish those properties.

## Evidence

The dashboard captures show the accepted and scope-blocked scenarios in the local web interface. Both are generated from the same evaluator used by the CLI.

The benchmark runs the evaluator repeatedly across all four scenarios, recording per-call elapsed time with the platform's monotonic performance counter. The median and nearest-rank 95th percentile are reported in nanoseconds. The checked-in sample was measured on Linux using the Python version recorded in the JSON.

## Boundary

The demo uses no external services, credentials, real repository operations or model calls. The HTTP server binds to the loopback interface. The architecture diagram is conceptual and omits implementation details of the private product.

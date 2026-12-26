# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
# SPDX-License-Identifier: MPL-2.0

"""Loopback-only dashboard for the synthetic workflow examples."""

import argparse
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from string import Template
from urllib.parse import parse_qs, urlsplit

from showcase.pipeline import SCENARIOS, evaluate

PAGE = Template("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MAXIMUS NEXUS · Workflow showcase</title>
<style>
* { box-sizing: border-box }
body { margin: 0; background: #0b1220; color: #e8eef9; font: 15px/1.5 system-ui, -apple-system, sans-serif }
header { border-bottom: 1px solid #253249; background: #101a2c }
.top { max-width: 1200px; margin: auto; padding: 20px 32px; display: flex; align-items: center; gap: 13px }
.mark { width: 40px; height: 40px; flex: none }
.brand { font-size: 17px; font-weight: 750; letter-spacing: .075em }
.sub { color: #9aacc7; font-size: 12px; letter-spacing: .04em }
.tag { margin-left: auto; border: 1px solid #304763; background: #18283d; padding: 5px 12px; border-radius: 20px; color: #a8c9fb; font-size: 12px }
main { max-width: 1200px; margin: auto; padding: 34px 32px 28px }
.eyebrow { color: #83b5ff; font-size: 11px; font-weight: 700; letter-spacing: .16em; text-transform: uppercase }
h1 { margin: 5px 0 4px; font-size: clamp(28px, 4vw, 42px); line-height: 1.18; letter-spacing: -.045em }
.lead { color: #a6b7d0; margin: 0 0 25px; font-size: 16px }
.layout { display: grid; grid-template-columns: 260px minmax(0,1fr); gap: 20px; align-items: start }
.panel { background: #111c2e; border: 1px solid #26354e; border-radius: 15px }
aside { padding: 19px 14px }
.label { color: #92a7c4; font-size: 11px; font-weight: 700; letter-spacing: .13em; text-transform: uppercase }
aside .label { padding: 0 8px 12px }
.nav { display: flex; align-items: center; gap: 10px; padding: 12px 10px; margin: 4px 0; text-decoration: none; color: #c4d1e5; border: 1px solid transparent; border-radius: 9px; font-size: 14px }
.nav:hover, .nav:focus-visible { background: #20324b; outline: none; border-color: #5279ab }
.nav.active { color: #e8f1ff; border-color: #426da9; background: #1a3151; font-weight: 650 }
.dot { width: 8px; height: 8px; border-radius: 50%; background: #6a7c96; flex: none }
.active .dot { background: #70a9ff; box-shadow: 0 0 0 4px #29486f }
.note { margin: 17px 8px 0; padding-top: 14px; border-top: 1px solid #293750; color: #90a4c0; font-size: 12px }
.workspace { padding: 23px; }
.headline { display: flex; justify-content: space-between; align-items: start; gap: 14px; border-bottom: 1px solid #26354e; padding-bottom: 20px; margin-bottom: 19px }
h2 { font-size: 25px; margin: 3px 0 3px; letter-spacing: -.035em; line-height: 1.3 }
.desc { color: #a8b9d0; margin: 0; }
.decision { white-space: nowrap; border-radius: 20px; padding: 6px 12px; font-size: 11px; font-weight: 750; letter-spacing: .08em }
.good { color: #79e3ba; background: #123c35; border: 1px solid #225b4a }
.bad { color: #ffb3a9; background: #432b35; border: 1px solid #70404b }
.muted { color: #afbdd0; background: #253247; border: 1px solid #34445e }
.stages { margin-top: 11px; display: grid; gap: 9px }
.stage { display: grid; grid-template-columns: 35px minmax(0,1fr) auto; align-items: center; gap: 12px; padding: 13px 14px; background: #162238; border: 1px solid #293a54; border-radius: 11px }
.num { display: grid; place-items: center; width: 33px; height: 33px; border-radius: 9px; background: #223450; color: #a8c7f2; font-size: 12px; font-weight: 700; font-variant-numeric: tabular-nums }
.stage h3 { margin: 0; font-size: 15px; font-weight: 680 }
.stage p { margin: 1px 0 0; font-size: 13px; color: #9eafc8 }
.pill { border-radius: 6px; padding: 3px 8px; font-size: 10px; font-weight: 750; letter-spacing: .06em }
.summary { margin-top: 19px; padding: 12px 14px; border-left: 3px solid #65a2fa; background: #172840; color: #b8cbe5; border-radius: 4px 9px 9px 4px; font-size: 13px }
footer { color: #8195b1; font-size: 12px; margin-top: 22px; text-align: center }
@media(max-width: 760px) {
 main { padding: 24px 16px } .top { padding: 14px 16px }
 .layout { grid-template-columns: 1fr } .workspace { padding: 16px }
 .headline { flex-wrap: wrap } .tag { font-size: 10px }
}
</style>
</head>
<body>
<header><div class="top">
<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#2356a0"/><path d="M8 28V12l12 13 12-13v16" fill="none" stroke="#dcecff" stroke-width="3" stroke-linejoin="round"/></svg>
<div><div class="brand">MAXIMUS NEXUS</div><div class="sub">ENGINEERING CONTROL PLANE</div></div>
<div class="tag">Public showcase</div>
</div></header>
<main>
<div class="eyebrow">Workflow explorer</div>
<h1>Execution evidence</h1>
<p class="lead">Explore how bounded changes move through deterministic gates.</p>
<div class="layout">
<aside class="panel"><div class="label">Scenarios</div>$links
<p class="note">Select a scenario to inspect its simulated decision path.</p></aside>
<section class="panel workspace" aria-label="Scenario result">
<div class="headline"><div><div class="label">Scenario result</div><h2>$title</h2><p class="desc">$description</p></div>
<span class="decision $decision_class">$decision</span></div>
<div class="label">Gate results</div>
<div class="stages">$stages</div>
<div class="summary">This dashboard uses synthetic inputs and local rules. No model calls, repository changes or external services are involved.</div>
</section>
</div>
<footer>MAXIMUS NEXUS · Independent demonstration</footer>
</main>
</body>
</html>""")


def render(key: str = "accepted") -> str:
    scenario = SCENARIOS[key]
    result = evaluate(scenario)
    links = []
    for name, item in SCENARIOS.items():
        active = " active" if name == key else ""
        current = ' aria-current="page"' if name == key else ""
        links.append(f'<a class="nav{active}" href="/?scenario={name}"{current}>'
                     f'<span class="dot"></span>{escape(item.title)}</a>')
    stages = []
    classes = {"PASS": "good", "FAIL": "bad", "SKIP": "muted"}
    for number, stage in enumerate(result.stages, 1):
        stages.append(f'<div class="stage"><span class="num">{number:02}</span>'
                      f'<div><h3>{escape(stage.name)}</h3><p>{escape(stage.detail)}</p></div>'
                      f'<span class="pill {classes[stage.status]}">{stage.status}</span></div>')
    return PAGE.substitute(
        links="".join(links), stages="".join(stages), title=escape(scenario.title),
        description=escape(scenario.description), decision=result.decision,
        decision_class="good" if result.decision == "ACCEPTED" else "bad",
    )


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/":
            self.send_error(404)
            return
        try:
            query = parse_qs(url.query, keep_blank_values=True, max_num_fields=10)
        except ValueError:
            self.send_error(400)
            return
        selectors = query.get("scenario", ["accepted"])
        if len(selectors) != 1 or not selectors[0]:
            self.send_error(400)
            return
        key = selectors[0]
        if key not in SCENARIOS:
            self.send_error(404)
            return
        body = render(key).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Showcase listening on http://127.0.0.1:{server.server_port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()

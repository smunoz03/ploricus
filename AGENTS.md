# Ploricus — Agent Guide

Ploricus is a local-only autonomous AI pentesting tool, derived from usestrix/strix
(Apache-2.0, see NOTICE). It has no telemetry, update check, or hosted-platform client.

## Running

```bash
docker build -t ploricus-sandbox:dev ./containers
export PLORICUS_LLM="<litellm model id>" LLM_API_KEY="<key>" PLORICUS_IMAGE="ploricus-sandbox:dev"
uv run ploricus -n -t ./ --scan-mode quick --max-budget 10   # headless; always use -n
```

- Requires Docker. Scans take minutes (`quick`) to hours (`deep`); run in the background.
- Exit codes (headless): `0` clean, `1` fatal error, `2` vulnerabilities found. A `0` only covers
  what was analyzed; check `run.json` (`status`, `llm_usage.cost`) before calling a run clean.
- Artifacts in `ploricus_runs/<run-name>/`: `penetration_test_report.md`, `vulnerabilities/*.md`,
  `vulnerabilities.json`, `findings.sarif`, `run.json`.
- Only scan targets the user is authorized to test.

## Contributing

- Python 3.12+, managed with `uv`. Install dev deps: `make dev-install`.
- Lint/format/type-check/security: `make check-all` (ruff, mypy, bandit).
- Tests: `uv run pytest`. Run from source: `uv run ploricus --target <target>`.
- Layout: `ploricus/agents` (agent graph + prompts), `ploricus/tools` (proxy, browser, terminal,
  scanners), `ploricus/runtime` (Docker sandbox), `ploricus/report` (findings, SARIF),
  `ploricus/skills` (knowledge packs the pentest agents load), `ploricus/interface` (CLI/TUI),
  `containers/` (sandbox image).
- Do not touch harness-internal networking: the in-container tool server (port 48081), the Caido
  bootstrap (`ploricus/runtime/caido_bootstrap.py`), and `containers/docker-entrypoint.sh`.

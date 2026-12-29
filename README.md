# Ploricus

Autonomous AI pentesting agents that run entirely on your machine: no telemetry,
no hosted platform, no update checks. Your model key, your Docker, your findings.

Ploricus is derived from [usestrix/strix](https://github.com/usestrix/strix)
(Apache-2.0); see [NOTICE](NOTICE) and [LICENSE](LICENSE).

## Setup

Requires Python 3.12+, [uv](https://docs.astral.sh/uv/) and Docker.

```bash
uv sync
docker build -t ploricus-sandbox:dev ./containers   # local sandbox image

export PLORICUS_LLM="openai/glm-5.1"                # any LiteLLM model id
export LLM_API_BASE="https://api.z.ai/api/paas/v4"  # optional, for OpenAI-compatible providers
export LLM_API_KEY="<your-api-key>"
export PLORICUS_IMAGE="ploricus-sandbox:dev"
```

## Run

```bash
uv run ploricus --target https://api.target.example --instruction "focus on authz"
uv run ploricus -n -t ./ --scan-mode quick          # headless
```

Only scan targets you are authorized to test.

Artifacts land in `ploricus_runs/<run-name>/` (`penetration_test_report.md`,
`vulnerabilities/*.md`, `vulnerabilities.json`, `findings.sarif`, `run.json`).
Headless exit codes: `0` clean, `1` fatal error, `2` vulnerabilities found.

## Configuration

| Variable | Purpose |
| --- | --- |
| `PLORICUS_LLM` | Model id (LiteLLM format) |
| `PLORICUS_IMAGE` | Sandbox image (default `ploricus-sandbox:dev`) |
| `PLORICUS_RUNTIME_BACKEND` | Sandbox runtime backend |
| `PLORICUS_REASONING_EFFORT` | Reasoning effort for the model |
| `PLORICUS_LLM_MAX_RETRIES` | LLM retry count |
| `LLM_API_KEY`, `LLM_API_BASE`, `LLM_TIMEOUT` | Generic LiteLLM passthroughs |

Config is persisted in `~/.ploricus/cli-config.json`. More detail is in `docs/`.

## Development

```bash
make dev-install
make check-all     # ruff, mypy, bandit
uv run pytest
```

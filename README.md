# gitleaks-mcp

[![Gitleaks MCP server](https://mcprush.com/badge/yashkumarnavadiya-gitleaks-mcp/card.svg)](https://mcprush.com/to/yashkumarnavadiya-gitleaks-mcp?ref=badge)
[![PyPI](https://img.shields.io/pypi/v/gitleaks-mcp.svg)](https://pypi.org/project/gitleaks-mcp/) [![CI](https://github.com/YashkumarNavadiya/gitleaks-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/YashkumarNavadiya/gitleaks-mcp/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![MCP Registry](https://img.shields.io/badge/MCP_Registry-Published-38bdf8.svg)](https://registry.modelcontextprotocol.io/)

Zero-dependency MCP server for Gitleaks secret and credential scanning in repos.

## Highlights

- **Zero runtime dependencies** — pure Python standard library (`urllib`, `json`, `subprocess`, `ssl`), minimal supply-chain footprint.
- **Token-efficient output** — compact structured JSON responses designed to conserve LLM context.
- **Dual transport** — `stdio` (default for desktop clients) and `--http` (Streamable HTTP on `127.0.0.1:8000/mcp`).

## Quickstart & Client Configuration

### Claude Desktop / Cursor / VS Code (`uvx`)

```json
{
  "mcpServers": {
    "gitleaks": {
      "command": "uvx",
      "args": [
        "gitleaks-mcp"
      ],
      "env": {
        "GITLEAKS_MCP_ALLOWED_ROOTS": "your-gitleaks-mcp-allowed-roots",
        "GITLEAKS_MCP_BIN": "your-gitleaks-mcp-bin"
      }
    }
  }
}
```

### CLI Usage (`pip` / `pipx`)

```bash
pip install gitleaks-mcp
gitleaks-mcp           # stdio (default)
gitleaks-mcp --http    # Streamable HTTP on 127.0.0.1:8000/mcp
```

## Tools (4)

| Tool | Description | Parameters |
|---|---|---|
| `gitleaks_status` | Check gitleaks binary availability | — |
| `gitleaks_detect` | Scan a repository or directory for leaked secrets (supports dry_run) | `source`*, `dry_run` |
| `gitleaks_protect` | Scan staged git changes for secrets before commit (supports dry_run) | `source`*, `dry_run` |
| `gitleaks_git_history` | Scan git commit log range for historical secrets (supports dry_run) | `source`*, `log_opts`, `dry_run` |

*Parameters marked with `*` are required.*

## Environment Variables

| Variable | Required | Secret | Description |
|---|---|---|---|
| `GITLEAKS_MCP_ALLOWED_ROOTS` | No | No | Optional path-separated allowed root directories |
| `GITLEAKS_MCP_BIN` | No | No | Optional path override for gitleaks binary |

## Security & License

- Scanned with `bandit` and tested with `pytest` on every commit via GitHub Actions CI.
- Dependabot vulnerability alerts and automated security updates enabled.
- **License:** MIT — see [LICENSE](LICENSE).

<!-- mcp-name: io.github.YashkumarNavadiya/gitleaks-mcp -->

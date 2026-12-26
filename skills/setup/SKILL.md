---
name: setup
description: Set up, list, check or remove MCP servers from this marketplace's menu (Exa, context7, Azure, Azure DevOps, AKS, DBHub databases, pgquery for Postgres tuning, Zotero, NotebookLM). Use when the user asks which MCP servers are available or installed, wants to add or connect one, or wants help when one of these fails to start.
---

# MCP server setup

Installing this plugin starts no server. Each one is added only when the user picks it.

## Menu

| Server | What it does | Needs | Secret values |
| --- | --- | --- | --- |
| `exa` | Web search and page fetch | nothing | none |
| `context7` | Current library documentation | nothing | none |
| `azure` | Azure services, including Kusto | Node, `az login` | none |
| `azure-devops` | Boards, repos, pipelines | Node, `az login`, organisation name | none |
| `aks` | Azure Kubernetes Service | `aks-mcp` binary, `az login` | none |
| `dbhub` | Query Postgres, MySQL, SQL Server, SQLite and more | Node 22.5+ | connection string |
| `pgquery` | Postgres tuning: query plans, index advice, health checks | uv | connection string |
| `zotero` | Zotero library | uv, Zotero desktop or an API key | API key (web library only) |
| `notebooklm` | NotebookLM notebooks | uv, a Google sign-in | none |

## Show what is available and installed

Run `claude mcp list` and show the menu with each server marked installed or not. A server
may also come from another plugin (`plugin:<name>:<server>`) or from claude.ai; say so
rather than adding it twice. The `/mcp` panel shows the live status in the current session.

## Add a server

1. Read `servers/<name>.md`, and only the one the user picked. The files are in this skill's folder.
2. Check its requirements. For anything missing, say what it is, link the official instructions
   and offer to help. Ask before installing anything.
3. Ask the scope: **this project only** (`local`, the default) or **all projects** (`user`).
4. Set the values it needs (see below).
5. Add it with the JSON in `servers/<name>.json`:
   `claude mcp add-json --scope <local|user> <name> "$(cat <this skill's folder>/servers/<name>.json)"`
6. Ask the user to restart Claude Code, then check the server in `/mcp`.

Remove one with `claude mcp remove <name> --scope <local|user>`.

## Values and secrets

The JSON holds variable names such as `${DBHUB_DSN}`, never values. Claude Code fills them
in when the server starts, from the `env` block of a settings file:

| Scope | File |
| --- | --- |
| All projects | `~/.claude/settings.json` |
| This project | `.claude/settings.local.json` |

```json
{ "env": { "VARIABLE_NAME": "value" } }
```

- **Non-secret values** (an organisation name): you may write them yourself. Merge into the
  existing file and keep every other key.
- **Secrets**: the user types them. Never ask for one in chat, and never print, `cat` or read a
  settings file or environment variable that holds one. Name the file, give the line with a
  placeholder, and let them edit it in their own editor.
- Before a secret goes into `.claude/settings.local.json`, check that
  `git check-ignore -q .claude/settings.local.json` succeeds. If not, add the path to `.gitignore`.
- Say once that these files are plain text, and that the values are also visible to commands
  run inside Claude Code. For databases, use a read-only account. A stricter option is to keep
  the secret in a password manager and export it in the shell that starts `claude`.

## Check and troubleshoot

- `/mcp` in a restarted session is the check that counts.
- `claude mcp list` names missing variables, but it does not read a project's settings files, so
  it reports values set in `.claude/settings.local.json` as missing when they are not.
- A project's values apply only after the folder has been trusted.
- The page of each server lists its common failures.

# NEXTME — Deferred / Future Work

Backlog items surfaced while designing and developing the current project. Not blocking the current build — revisit each when relevant.

- **mcporter** (`steipete/mcporter`) — explicitly excluded from `essentials` this round. No plugin home decided yet. Candidate: `skillcraft`, alongside the installer skill.
- **google-workspace** bundle (`taylorwilsdon/google_workspace_mcp` vs `gws` CLI) — deferred, review later.
- **ml** bundle (MLflow MCP — official traces-only + `kkruglik/mlflow-mcp` for experiments/registry — + Hugging Face MCP) — deprioritized this round.
- **security** bundle (Semgrep Guardian — note it needs account auth, unlike the bare `semgrep-mcp`) — deprioritized this round.
- setup **github actions** to re-build and deploy plugins on a regular schedule (e.g., nightly) — not yet done, but would be nice to have.
- **Check the `codex` plugin's vendored pin (`bundles.yaml`'s `ref: v1.0.6`) against upstream `openai/codex-plugin-cc` releases periodically** and bump with `./build.py --plugin codex --fetch` after review — nothing here auto-detects a stale pin (relates to the "no scheduled rebuild" item below).

# Zotero

Search your library and read item metadata and full text.

- Docs: https://github.com/kujenga/zotero-mcp
- Needs: uv (https://docs.astral.sh/uv/getting-started/installation/).
- Local library (default, no values): Zotero desktop running, with Settings > Advanced >
  "Allow other applications on this computer to communicate with Zotero" ticked.
- Web library instead: set `ZOTERO_LOCAL` to `false`, plus `ZOTERO_LIBRARY_ID` (not secret, your
  user ID) and `ZOTERO_API_KEY` (secret), both from https://www.zotero.org/settings/keys.
  `ZOTERO_LIBRARY_TYPE` is `user` or `group`.
- Check: ask to search the library for a known title.
- Failures: connection refused in local mode means Zotero is closed or the setting is off.

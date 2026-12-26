# NotebookLM

Query and manage NotebookLM notebooks. It is a community tool that uses undocumented Google
APIs, so a change on Google's side can break it.

- Docs: https://github.com/jacob-bd/gemini-notebook-mcp-cli
- Needs: uv; then `uv tool install notebooklm-mcp-cli`, which provides `nlm` and `notebooklm-mcp`.
- Sign in: the user runs `nlm login`, which opens a browser. Repeat when the session expires.
- Values: none.
- Check: ask to list notebooks.
- Failures: authentication errors mean `nlm login` again; `nlm doctor` diagnoses the rest.

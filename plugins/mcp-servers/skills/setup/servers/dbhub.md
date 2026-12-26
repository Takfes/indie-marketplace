# DBHub

One server for Postgres, MySQL, MariaDB, SQL Server, SQLite and more, by Bytebase.

- Docs: https://dbhub.ai and https://github.com/bytebase/dbhub
- **Pick this** to browse and query data, on any of these engines. **Pick `pgquery`** to tune or
  diagnose a Postgres database (query plans, index advice, health checks). Both can be installed.
- Needs: Node 22.5 or newer. No Docker.
- Before adding: copy `dbhub.toml` from this folder to `~/.config/dbhub/dbhub.toml`, unless the
  user already has one there. The plugin's own folder moves on every update, so do not point at it.
- Values: `DBHUB_DSN` (secret, contains the password), for example
  `postgres://user:password@localhost:5432/dbname`. Other formats:
  https://dbhub.ai/docs/supported-databases. Special characters in a password must be URL-encoded.
- A different database per project: add the server once with `--scope user`, then set
  `DBHUB_DSN` in each project's `.claude/settings.local.json`.
- Read-only mode is a guard against accidents, not a permission boundary. Use a read-only account.
- Check: ask to list the tables.
- Failures: "references unset environment variable(s): DBHUB_DSN" means it is not set;
  connection refused means the host or port is wrong or the database is not running.

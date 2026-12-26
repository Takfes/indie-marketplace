# pgquery (Postgres MCP Pro)

Postgres only, by Crystal DBA: query plans, slow queries, index advice and database health
checks, plus schema browsing and SQL.

- Docs: https://github.com/crystaldba/postgres-mcp
- **Pick this** to tune or diagnose a Postgres database. **Pick `dbhub`** to browse and query
  data, or for any other engine. Both can be installed.
- Needs: uv (https://docs.astral.sh/uv/getting-started/installation/), which fetches Python
  3.12 or newer if needed. No Docker.
- Values: `PGQUERY_URI` (secret, contains the password), for example
  `postgresql://user:password@localhost:5432/dbname`. URL-encode special characters.
- Restricted mode allows read-only SQL. It is a guard, not a permission boundary: use a
  read-only account.
- Optional, for slow-query and index advice, run once by a database admin:
  `CREATE EXTENSION IF NOT EXISTS pg_stat_statements;` (also needs it in
  `shared_preload_libraries` and a restart) and `CREATE EXTENSION IF NOT EXISTS hypopg;`
  (may need an OS package). Managed cloud databases usually have both available.
- Check: ask for a database health check.
- Failures: a connection error means `PGQUERY_URI` is unset or wrong, or the database is not
  running.

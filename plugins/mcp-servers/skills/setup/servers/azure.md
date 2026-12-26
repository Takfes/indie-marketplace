# Azure MCP

Microsoft's server for Azure services, including Azure Data Explorer (Kusto).

- Docs: https://github.com/microsoft/mcp/tree/main/servers/Azure.Mcp.Server
- Needs: Node 22 or newer; the Azure CLI (https://learn.microsoft.com/cli/azure/install-azure-cli),
  signed in with `az login`.
- Values: none.
- It can change resources your account can change. To block writes, add `"--read-only"` to `args`.
  For Kusto, a Viewer role on the database is the firmer guard.
- Check: ask to list subscriptions.
- Failures: authentication errors mean `az login` has expired or the wrong tenant is active
  (`az account show`).

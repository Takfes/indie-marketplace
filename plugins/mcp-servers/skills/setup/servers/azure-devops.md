# Azure DevOps

Microsoft's server for work items, repos, pipelines and wikis.

- Docs: https://github.com/microsoft/azure-devops-mcp
- Needs: Node 20 or newer; the Azure CLI, signed in with `az login`.
- Values: `AZDEVOPS_ORG` (not secret), the `contoso` in `https://dev.azure.com/contoso`.
- To load fewer tools, append `-d` and domains to `args`, for example `"-d", "core", "work-items"`.
- Check: ask to list projects.
- Failures: a literal `${AZDEVOPS_ORG}` in errors means the variable is not set; 401 means
  `az login` is on an account without access to the organisation.

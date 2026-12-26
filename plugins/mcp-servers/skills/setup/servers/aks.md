# AKS

Microsoft's server for Azure Kubernetes Service.

- Docs: https://github.com/Azure/aks-mcp
- Needs: the `aks-mcp` binary on `PATH`; the Azure CLI, signed in with `az login`; a kubeconfig
  for cluster commands (`az aks get-credentials`).
- Install: download the build for this OS and CPU from
  https://github.com/Azure/aks-mcp/releases/latest, rename it to `aks-mcp`, make it executable and
  put it in a directory on `PATH` such as `~/.local/bin`. `aks-mcp --help` confirms it runs.
- Values: none.
- It is read-only by default. `"--access-level", "readwrite"` in `args` allows changes.
- Check: ask to list AKS clusters.
- Failures: "command not found" means the binary is not on the `PATH` Claude Code starts with.

c.ServerProxy.host_allowlist = lambda handler, host: (
    host.endswith("monapipe.svc.cluster.local")
)

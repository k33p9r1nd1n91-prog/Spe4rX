"""Recon engine: wraps deterministic tools, emits structured JSON."""
import json
from pathlib import Path
from safety.safety import safe_run, ScopeManager, RateLimiter

class ReconEngine:
    def __init__(self, scope_manager, rate_limiter, state_store):
        self.scope = scope_manager
        self.rl = rate_limiter
        self.state = state_store

    def run_subfinder(self, domain):
        self.scope.gate(domain)
        self.rl.wait(domain)
        r = safe_run(["subfinder", "-d", domain, "-silent"], timeout=300)
        subs = [s.strip() for s in r["stdout"].splitlines() if s.strip()]
        in_scope = [s for s in subs if self.scope.in_scope(s)]
        for s in in_scope:
            self.state.add_target(s)
        return in_scope

    def run_httpx(self, hosts):
        hosts = [h for h in hosts if self.scope.in_scope(h)]
        if not hosts:
            return []
        self.rl.probe_pause()
        inp = "\n".join(hosts)
        r = safe_run(["httpx", "-silent", "-json", "-status-code", "-tech-detect"], timeout=300, capture=True)
        # httpx reads stdin; pass via file to be safe
        Path("/tmp/hosts.txt").write_text(inp)
        r = safe_run(["httpx", "-l", "/tmp/hosts.txt", "-silent", "-json", "-status-code", "-tech-detect"], timeout=300)
        out = []
        for line in r["stdout"].splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                out.append(obj)
            except Exception:
                continue
        endpoints = [{"url": o.get("url"), "status": o.get("status_code"), "tech": o.get("tech"), "tested": False} for o in out if o.get("url")]
        self.state.add_endpoints(endpoints)
        return endpoints

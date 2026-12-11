"""Centralized safety: rate limiting, scope gating, and safe subprocess execution."""
import subprocess
import time
import json
from pathlib import Path
from collections import defaultdict
from threading import Lock

RATE_LIMIT = 10  # req/s per host
PROBE_PAUSE = 2.0  # seconds between active probes


class ScopeManager:
    def __init__(self, scope_path):
        self.scope = json.loads(Path(scope_path).read_text())
        self.hosts = set(self.scope.get("in_scope", []))
        self.exclusions = set(self.scope.get("exclusions", []))
        self.headers = self.scope.get("headers", {})

    def in_scope(self, host):
        if host in self.exclusions:
            return False
        for excl in self.exclusions:
            if host.endswith(excl.lstrip("*")):
                return False
        # allow subdomains of in-scope hosts
        for h in self.hosts:
            if host == h or host.endswith("." + h):
                return True
        return False

    def gate(self, host):
        if not self.in_scope(host):
            raise PermissionError(f"Out of scope: {host}")


class RateLimiter:
    def __init__(self):
        self._lock = Lock()
        self._last = defaultdict(float)

    def wait(self, host):
        with self._lock:
            now = time.time()
            elapsed = now - self._last[host]
            min_interval = 1.0 / RATE_LIMIT
            if elapsed < min_interval:
                time.sleep(min_interval - elapsed)
            self._last[host] = time.time()

    def probe_pause(self):
        time.sleep(PROBE_PAUSE)


def safe_run(cmd, timeout=120, capture=True):
    try:
        r = subprocess.run(cmd, capture_output=capture, text=True, timeout=timeout)
        return {"rc": r.returncode, "stdout": r.stdout, "stderr": r.stderr}
    except subprocess.TimeoutExpired:
        return {"rc": -1, "stdout": "", "stderr": "timeout"}
    except Exception as e:
        return {"rc": -1, "stdout": "", "stderr": str(e)}

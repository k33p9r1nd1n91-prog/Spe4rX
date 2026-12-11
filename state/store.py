"""Persistent state store: scope, targets, endpoints, findings, evidence."""
import json
from pathlib import Path

class StateStore:
    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        (self.root / "evidence").mkdir(exist_ok=True)
        self._files = {
            "targets": self.root / "targets.json",
            "endpoints": self.root / "endpoints.json",
            "findings": self.root / "findings.json",
        }
        for f in self._files.values():
            if not f.exists():
                f.write_text("[]")

    def _load(self, key):
        return json.loads(self._files[key].read_text())

    def _save(self, key, data):
        self._files[key].write_text(json.dumps(data, indent=2))

    def add_target(self, target):
        data = self._load("targets")
        if target not in data:
            data.append(target)
            self._save("targets", data)

    def add_endpoints(self, endpoints):
        data = self._load("endpoints")
        seen = {e.get("url") for e in data}
        for e in endpoints:
            if e.get("url") not in seen:
                data.append(e)
                seen.add(e.get("url"))
        self._save("endpoints", data)

    def tested_urls(self):
        return {e.get("url") for e in self._load("endpoints") if e.get("tested")}

    def mark_tested(self, url):
        data = self._load("endpoints")
        for e in data:
            if e.get("url") == url:
                e["tested"] = True
        self._save("endpoints", data)

    def add_finding(self, finding):
        data = self._load("findings")
        data.append(finding)
        self._save("findings", data)

    def findings(self):
        return self._load("findings")

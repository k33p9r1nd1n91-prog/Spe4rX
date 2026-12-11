"""API key management: load from env or config file, never commit secrets."""
import os, json
from pathlib import Path

class ApiKeys:
    def __init__(self, config_path=None):
        self.keys = {}
        if config_path and Path(config_path).exists():
            self.keys = json.loads(Path(config_path).read_text())
        # env overrides
        for k in ("HACKERONE_TOKEN", "GITHUB_TOKEN", "OPENAI_API_KEY"):
            v = os.getenv(k)
            if v:
                self.keys[k.lower()] = v

    def get(self, name):
        return self.keys.get(name)

    def has(self, name):
        return name in self.keys and bool(self.keys[name])

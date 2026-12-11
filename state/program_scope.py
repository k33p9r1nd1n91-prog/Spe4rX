"""Per-program scope loader."""
import json
from pathlib import Path

class ProgramScope:
    def __init__(self, programs_root="programs"):
        self.root = Path(programs_root)

    def load(self, name):
        p = self.root / name / "scope.json"
        if not p.exists():
            raise FileNotFoundError(f"No scope for program: {name}")
        return json.loads(p.read_text())

    def list_programs(self):
        return [d.name for d in self.root.iterdir() if d.is_dir() and (d/"scope.json").exists()]

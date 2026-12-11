"""Example plugin: wraps subfinder via framework."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from tools.framework import Tool, registry
from safety.safety import safe_run

class SubfinderTool(Tool):
    name = "subfinder"
    description = "Subdomain enumeration"

    def run(self, domain, **kwargs):
        return safe_run(["subfinder", "-d", domain, "-silent"])

registry.register(SubfinderTool())

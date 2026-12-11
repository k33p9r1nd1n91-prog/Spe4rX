"""Tool framework: registry, plugin discovery, unified interface."""
import importlib, pkgutil, os, sys
from abc import ABC, abstractmethod

class Tool(ABC):
    name = ""
    description = ""

    @abstractmethod
    def run(self, **kwargs):
        raise NotImplementedError

    def available(self):
        import shutil
        return shutil.which(self.name) is not None

class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def register(self, tool):
        self._tools[tool.name] = tool

    def get(self, name):
        return self._tools.get(name)

    def list(self):
        return list(self._tools.keys())

    def available(self):
        return {n: t.available() for n, t in self._tools.items()}

    def run(self, name, **kwargs):
        t = self.get(name)
        if not t:
            raise KeyError(f"Unknown tool: {name}")
        return t.run(**kwargs)

    def autodiscover(self, package="tools"):
        for m in pkgutil.iter_modules([os.path.dirname(__file__)]):
            if m.name in ("__init__", "parrot_tools", "framework"):
                continue
            try:
                mod = importlib.import_module(f"tools.{m.name}")
                for attr in dir(mod):
                    obj = getattr(mod, attr)
                    if isinstance(obj, type) and issubclass(obj, Tool) and obj is not Tool:
                        self.register(obj())
            except Exception as e:
                print(f"skip {m.name}: {e}")

registry = ToolRegistry()

import importlib
import pkgutil
from typing import Dict, List, Optional, Type

from .base_backend import BaseBackend


class BackendManager:
    """
    Discovers, loads, and manages all CortyxTower backends.
    Provides:
    - auto-discovery of backend_* modules
    - instantiation of backend classes
    - availability filtering
    - backend selection by name
    - fallback logic
    """

    def __init__(self):
        self.backends: Dict[str, BaseBackend] = {}
        self.available_backends: Dict[str, BaseBackend] = {}
        self.unavailable_backends: Dict[str, BaseBackend] = {}

        self._discover_backends()
        self._classify_backends()

    # ---------------------------------------------------------
    # Backend Discovery
    # ---------------------------------------------------------
    def _discover_backends(self):
        """
        Auto-discovers all backend modules in this package.
        Looks for files named backend_*.py and loads their classes.
        """
        import os
        package = __package__.replace(".manager_backends", "")
        package_path = os.path.dirname(__file__)

        for module_info in pkgutil.iter_modules([package_path]):
            module_name = module_info.name

            if not module_name.startswith("backend_"):
                continue

            module = importlib.import_module(f"{package}.{module_name}")

            # Find subclasses of BaseBackend inside the module
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if (
                        isinstance(attr, type)
                        and issubclass(attr, BaseBackend)
                        and attr is not BaseBackend
                ):
                    backend_instance = attr()
                    self.backends[backend_instance.name] = backend_instance

    # ---------------------------------------------------------
    # Classification
    # ---------------------------------------------------------
    def _classify_backends(self):
        """
        Separates available vs unavailable backends.
        """
        for name, backend in self.backends.items():
            if backend.available:
                self.available_backends[name] = backend
            else:
                self.unavailable_backends[name] = backend

    # ---------------------------------------------------------
    # Public API
    # ---------------------------------------------------------
    def list_backends(self) -> List[str]:
        return list(self.backends.keys())

    def list_available(self) -> List[str]:
        return list(self.available_backends.keys())

    def list_unavailable(self) -> List[str]:
        return list(self.unavailable_backends.keys())

    def get_backend(self, name: str) -> Optional[BaseBackend]:
        """
        Returns a backend by name, even if unavailable.
        """
        return self.backends.get(name)

    def get_best_backend(self) -> Optional[BaseBackend]:
        """
        Returns the first available backend.
        Later: add priority rules, scoring, routing logic.
        """
        if self.available_backends:
            # Simple: pick the first available backend
            return next(iter(self.available_backends.values()))
        return None

    # ---------------------------------------------------------
    # Routing Helper
    # ---------------------------------------------------------
    def generate(self, prompt: str, backend_name: Optional[str] = None) -> str:
        """
        Unified entrypoint for generating text from any backend.
        """
        backend = None

        # Explicit backend requested
        if backend_name:
            backend = self.get_backend(backend_name)
            if backend and backend.available:
                return backend.generate(prompt)
            return f"[Backend '{backend_name}' unavailable]"

        # Auto mode
        backend = self.get_best_backend()
        if backend:
            return backend.generate(prompt)

        return "[No available backends]"

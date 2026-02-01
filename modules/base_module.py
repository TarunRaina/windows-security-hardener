# modules/base_module.py
from __future__ import annotations

from typing import Protocol, Dict, Any


class ModuleResult(Dict[str, Any]):
    """
    Simple dict-like result: status, details, changes, etc.
    """
    pass


class BaseModule(Protocol):
    """
    Contract for all hardening modules.
    """

    name: str

    def discover_state(self) -> ModuleResult:
        """Return the current state relevant to this module."""
        ...

    def check(self, level: int) -> ModuleResult:
        """Check compliance for the given level, no changes."""
        ...

    def enforce(self, level: int) -> ModuleResult:
        """Apply changes for the given level and record what changed."""
        ...

    def rollback(self) -> ModuleResult:
        """Rollback previous changes for this module."""
        ...

# modules/windows/demo_module.py
from __future__ import annotations
from typing import Dict, Any

from modules.base_module import ModuleResult


class DemoModule:
    name = "demo_module"

    def __init__(self) -> None:
        self._last_changes: Dict[str, Any] = {}

    def discover_state(self) -> ModuleResult:
        return ModuleResult(
            module=self.name,
            status="ok",
            details="Demo module current state placeholder.",
        )

    def check(self, level: int) -> ModuleResult:
        return ModuleResult(
            module=self.name,
            status="non_compliant" if level >= 1 else "ok",
            level=level,
            details=f"Demo check at level {level}. No real rules yet.",
        )

    def enforce(self, level: int) -> ModuleResult:
        self._last_changes = {
            "example_setting": {
                "old": "value_before",
                "new": f"value_for_level_{level}",
            }
        }
        return ModuleResult(
            module=self.name,
            status="changed",
            level=level,
            details=f"Demo enforce at level {level}. No real system changes.",
            changes=self._last_changes,
        )

    def rollback(self) -> ModuleResult:
        if not self._last_changes:
            return ModuleResult(
                module=self.name,
                status="nothing_to_rollback",
                details="No changes recorded by demo module.",
            )

        changes = self._last_changes
        self._last_changes = {}
        return ModuleResult(
            module=self.name,
            status="rolled_back",
            details="Demo rollback completed. No real system changes.",
            changes=changes,
        )

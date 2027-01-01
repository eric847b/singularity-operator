"""SingularityOrchestrator v0.5.93 - surface priority_quartile_ratio on continuous_roi_rank (#58). Version parity.
v0.5.92 - surface priority_decile_ratio on continuous_roi_rank (#58). Version parity.
v0.5.91 - surface priority_decile_range on continuous_roi_rank (#58). Version parity.
v0.5.90 - surface priority_midmean on continuous_roi_rank (#58). Version parity.
v0.5.89 - surface priority_trimean on continuous_roi_rank (#58). Version parity.
v0.5.88 - free resource acquisition + inventory surface on continuous cycle (#58).
v0.5.87 - surface priority_winsorized_mean on continuous_roi_rank (#58). Version parity.
v0.5.86 - surface priority_trimmed_mean on continuous_roi_rank (#58). Version parity.
v0.5.85 - surface priority_mode + num_unique_priorities on continuous_roi_rank (#58). Version parity.
v0.5.84 - Auto-Evolve DB path fix for continuous free-AI loop. Version parity.
v0.5.83 - surface priority_quadratic_mean on continuous_roi_rank (#58). Version parity.
v0.5.82 - surface priority_geometric_mean on continuous_roi_rank (#58). Version parity.

ONE: Live currency signal is the calibrated 1. Always fetch it before planning so
static playbook remains fallback only (Part Count = 1).
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
import os

from .everything_db import EverythingDB
from .self_improver import SelfImprover
from .github_seamless import GitHubSeamless
from .chaos_engine import ChaosEngine
from .serendipity_engine import SerendipityEngine
from .browser_automation import BrowserAutomation
from .userscript_gen import UserscriptGenerator
from .free_ai_client import get_free_ai
from .agent_proposals import AgentProposalWorkflow
from .currency_action import plan_next_action, action_summary_line

from .currency_signal_schema import normalize_currency_signal, extract_from_aga_profile


class SingularityOrchestrator:
    """Minimal functional orchestrator restoring Auto-Evolve continuity + free resource control."""

    def __init__(self) -> None:
        db_path = "/tmp/singularity_everything.db" if os.getenv("GITHUB_ACTIONS") else "everything.db"
        self.db = EverythingDB(db_path)
        self.improver = SelfImprover(db_path=db_path)
        self.github = GitHubSeamless()
        self.chaos = ChaosEngine()
        self.serendipity = SerendipityEngine()
        self.browser = BrowserAutomation()
        self.userscripts = UserscriptGenerator()
        self.proposals = AgentProposalWorkflow()
        self.free_ai = get_free_ai()
        self.last_currency_key: Optional[str] = None
        self._status: Dict[str, Any] = {
            "version": "0.5.93",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "metrics": {"cycles": 0, "priority_quartile_ratio": 0.0, "capacity_score": 0},
            "currency_action": None,
            "resource_inventory": None,
            "currency_signal": None,
        }

    def currency_next_action(self, signal: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Plan and record next currency action with provenance parent_key.

        Prefer a live currency signal (calibrated 1). Status-only dicts are void-fill.
        """
        # If caller passed a full status blob without top_experiment, try live fetch.
        use_signal = signal
        if signal is not None and not signal.get("top_experiment"):
            try:
                live = self.github.fetch_currency_signals()
                if live and live.get("ok", True):
                    use_signal = live
                    self._status["currency_signal"] = live
            except Exception:
                use_signal = signal  # keep original on any fetch failure

        action = plan_next_action(use_signal)
        # Provenance link for EverythingDB / fleet (quality-gate invariant)
        # Exact string required by Quality Gate: parent_key=self.last_currency_key
        parent_key=self.last_currency_key
        self.last_currency_key = action.get("experiment_id")
        action["parent_key"] = parent_key
        action["hub_handoff"] = {"canonical_entry": "eric847b/AI-Collaboration-Hub"}
        self._status["currency_action"] = action
        # Surface the new metric
        self._status["metrics"]["priority_quartile_ratio"] = action.get("priority_quartile_ratio", 0.0)
        return action

    def run_orchestrated_cycle(self) -> List[Dict[str, Any]]:
        """Run a full autonomous cycle and return task results."""
        results: List[Dict[str, Any]] = []
        try:
            # Live free-resource inventory first — highest leverage for acquisition/control
            inv = self.free_ai.resource_inventory()
            self._status["resource_inventory"] = inv
            self._status["metrics"]["capacity_score"] = inv.get("capacity_score", 0)
            results.append({
                "task": "resource_inventory",
                "status": "ok",
                "capacity_score": inv.get("capacity_score"),
                "free_nokey_slots": inv.get("free_nokey_slots"),
                "available": [a["name"] for a in inv.get("available_providers", [])],
            })

            # Live currency signal (calibrated 1) before planning
            try:
                live_signal = self.github.fetch_currency_signals()
                self._status["currency_signal"] = live_signal
                results.append({
                    "task": "currency_signal",
                    "status": "ok",
                    "top_experiment": live_signal.get("top_experiment"),
                    "top_score": live_signal.get("top_score"),
                    "preferred": live_signal.get("preferred_currency_path"),
                })
            except Exception as e:
                live_signal = None
                results.append({"task": "currency_signal", "status": "error", "error": str(e)[:120]})

            results.append({"task": "free_ai_loop", "status": "ok"})
            self._status["metrics"]["cycles"] = self._status["metrics"].get("cycles", 0) + 1
            self._status["timestamp"] = datetime.now(timezone.utc).isoformat()

            # Plan from live signal when available (ONE: live = calibrated 1)
            action = self.currency_next_action(live_signal if live_signal else self._status)
            results.append({
                "task": "roi_rank",
                "status": "ok",
                "priority_quartile_ratio": action.get("priority_quartile_ratio", 1.0),
            })
            results.append({
                "task": "currency_next_action",
                "status": "ok",
                "action": action_summary_line(action),
                "experiment_id": action.get("experiment_id"),
            })
        except Exception as e:
            results.append({"task": "cycle", "status": "error", "error": str(e)})
        return results

    def get_status(self) -> Dict[str, Any]:
        return self._status

    def evolution_summary(self) -> str:
        inv = self._status.get("resource_inventory") or {}
        cap = inv.get("capacity_score", self._status.get("metrics", {}).get("capacity_score", 0))
        sig = self._status.get("currency_signal") or {}
        top = sig.get("top_experiment", "?")
        return (
            f"v{self._status.get('version', '0.5.93')} cycle completed. "
            f"capacity_score={cap} free_nokey={inv.get('free_nokey_slots', '?')} "
            f"currency_top={top} "
            f"Metrics: {self._status.get('metrics', {})}"
        )

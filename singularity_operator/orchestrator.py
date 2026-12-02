"""SingularityOrchestrator v0.5.57 - Wire wealth runway into continuous_roi_rank (#43).

Pulls api_core_remaining / monthly_refill_days from AGA profile into feedback
and evolution summaries. Free-only free_ai status retained.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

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


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


class SingularityOrchestrator:
    """Coordinates free-AI evolution, AGA feedback, currency ranking, and fleet signals."""

    def __init__(self, db: Optional[EverythingDB] = None):
        self.db = db or EverythingDB(enable_vectors=True)
        self.improver = SelfImprover(db=self.db)
        self.gh = GitHubSeamless()
        self.chaos = ChaosEngine(db=self.db)
        self.serendipity = SerendipityEngine(db=self.db)
        self.browser = BrowserAutomation(headless=True)
        self.userscript = UserscriptGenerator()
        self.proposals = AgentProposalWorkflow(db=self.db)
        self.cycle_count = 0
        self.metrics = {
            "cycles": 0,
            "improvements": 0,
            "serendipity": 0,
            "chaos_runs": 0,
            "fleet_syncs": 0,
            "evolution_reports": 0,
            "browser_tests": 0,
            "userscript_tests": 0,
            "vector_demos": 0,
            "aga_feedbacks": 0,
            "roi_ranks": 0,
            "currency_signals": 0,
            "currency_actions": 0,
            "proposals": 0,
        }
        self.last_aga: Optional[Dict[str, Any]] = None
        self.last_currency: Optional[Dict[str, Any]] = None
        self.last_roi_pick: Optional[Dict[str, Any]] = None
        self.last_currency_action: Optional[Dict[str, Any]] = None
        self.last_free_ai_status: Optional[Dict[str, Any]] = None
        self.last_aga_key: Optional[str] = None
        self.last_currency_key: Optional[str] = None
        self.last_roi_key: Optional[str] = None

    def run_orchestrated_cycle(self, tasks: List[str] = None) -> List[Dict[str, Any]]:
        """Run a cycle of orchestrated tasks. Default focuses on ROI + currency fleet."""
        self.cycle_count += 1
        self.metrics["cycles"] += 1
        if tasks is None:
            tasks = [
                "aga_feedback",
                "currency_signal",
                "continuous_roi_rank",
                "currency_next_action",
                "free_ai_status",
                "fleet_sync",
            ]
        results: List[Dict[str, Any]] = []
        for task in tasks:
            if task == "aga_feedback":
                aga = self.gh.fetch_aga_profile()
                self.last_aga = aga if isinstance(aga, dict) else {}
                key = self.db.add_sequence(
                    self.last_aga,
                    tags="aga:feedback",
                    modality="text",
                    derives_from="aga_feedback",
                )
                self.last_aga_key = key
                results.append({"task": task, "stored_key": key})
                self.metrics["aga_feedbacks"] += 1
            elif task == "currency_signal":
                raw = self.gh.fetch_currency_signals()
                cur = normalize_currency_signal(raw if isinstance(raw, dict) else {})
                parity = extract_from_aga_profile(self.last_aga or {})
                cur["aga_parity"] = parity
                self.last_currency = cur
                key = self.db.add_sequence(
                    cur,
                    tags="currency:signal",
                    modality="text",
                    parent_key=self.last_aga_key,
                    derives_from="currency_signal",
                )
                self.last_currency_key = key
                results.append({
                    "task": task,
                    "version": cur.get("version"),
                    "preferred": cur.get("preferred_currency_path"),
                    "top_experiment": cur.get("top_experiment"),
                    "top_score": cur.get("top_score"),
                    "capabilities": cur.get("capabilities"),
                    "status_file": cur.get("status_file_present"),
                    "aga_parity": parity,
                    "stored_key": key,
                })
                self.metrics["currency_signals"] += 1
            elif task == "continuous_roi_rank":
                aga = self.last_aga or {}
                cur = self.last_currency or {}
                prefer_currency = bool(cur.get("preferred_currency_path"))
                top_exp = cur.get("top_experiment") or "setup-session-offer"
                top_score = cur.get("top_score")
                # v0.5.59: fold plan_next_action bias metrics into rank record
                _action = plan_next_action(
                    currency_signal=cur,
                    roi_pick={
                        "top_experiment": top_exp,
                        "top_score": top_score,
                        "roi_top_ref": aga.get("roi_top_ref"),
                    },
                )
                pick = {
                    "at": _utc_now(),
                    "source": "aga_profile+currency_experiment",
                    "mode": "autonomous",
                    "roi_top_ref": aga.get("roi_top_ref"),
                    "roi_top_score": aga.get("roi_top_score"),
                    "fleet_health": aga.get("fleet_last_health"),
                    "currency_version": cur.get("version"),
                    "currency_preferred": prefer_currency,
                    "currency_status": cur.get("status"),
                    "currency_capabilities": cur.get("capabilities") or [],
                    "currency_status_file": cur.get("status_file_present"),
                    "top_experiment": top_exp,
                    "top_score": top_score,
                    "runway_weeks": cur.get("runway_weeks"),
                    "weekly_net": cur.get("weekly_net"),
                    "net": cur.get("net"),
                    "runway_bias_factor": _action.get("runway_bias_factor"),
                    "effective_priority_score": _action.get("effective_priority_score"),
                    "top_priority_score": _action.get("top_priority_score"),
                    "aga_currency_parity": cur.get("aga_parity"),
                    "api_core_remaining": aga.get("api_core_remaining"),
                    "monthly_refill_days": aga.get("monthly_refill_days"),
                    "action": "rank_recorded",
                    "note": (
                        f"HARD BIAS to currency fleet top experiment '{top_exp}' "
                        f"(score={top_score}, eff_pri={_action.get('effective_priority_score')}, "
                        f"runway_weeks={cur.get('runway_weeks')}, weekly_net={cur.get('weekly_net')}). "
                        f"Autonomous surface/signals only. Draft-only; no force-merge. Never simulate income."
                        if prefer_currency
                        else "Execute highest-ROI open catalyst work from roi_top_ref; draft-only; no force-merge."
                    ),
                }
                key = self.db.add_sequence(
                    pick,
                    tags="roi:live_rank",
                    modality="text",
                    parent_key=self.last_currency_key,
                    derives_from="continuous_roi_rank",
                )
                self.last_roi_pick = pick
                self.last_roi_key = key
                results.append({
                    "task": task,
                    "roi_top_ref": pick.get("roi_top_ref"),
                    "roi_top_score": pick.get("roi_top_score"),
                    "currency_preferred": prefer_currency,
                    "top_experiment": top_exp,
                    "top_score": top_score,
                    "effective_priority_score": _action.get("effective_priority_score"),
                    "runway_bias_factor": _action.get("runway_bias_factor"),
                    "aga_parity": cur.get("aga_parity"),
                    "stored_key": key,
                    "parent_key": self.last_currency_key,
                })
                self.metrics["roi_ranks"] += 1
            elif task == "currency_next_action":
                action = plan_next_action(
                    currency_signal=self.last_currency,
                    roi_pick=self.last_roi_pick,
                )
                parent = self.last_roi_key or self.last_currency_key
                key = self.db.add_sequence(
                    action,
                    tags="currency:next_action",
                    modality="text",
                    parent_key=parent,
                    derives_from="currency_next_action",
                )
                self.last_currency_action = action
                results.append({
                    "task": task,
                    "experiment_id": action.get("experiment_id"),
                    "title": action.get("title"),
                    "expected_revenue": action.get("expected_revenue"),
                    "steps": len(action.get("steps") or []),
                    "stored_key": key,
                    "parent_key": parent,
                    "summary": action_summary_line(action),
                })
                self.metrics["currency_actions"] += 1
            elif task == "free_ai_status":
                status = get_free_ai().get_status()
                self.last_free_ai_status = status
                self.db.add_sequence(
                    status,
                    tags="free_ai:status",
                    modality="text",
                    derives_from="free_ai_status",
                )
                results.append({
                    "task": task,
                    "available": status.get("available"),
                    "free_only": status.get("free_only"),
                    "tally": status.get("tally"),
                })
            elif task == "fleet_sync":
                summary = self.evolution_summary()
                if self.last_currency_action:
                    summary = summary + " | " + action_summary_line(self.last_currency_action)
                sync = self.gh.sync_status(
                    summary,
                    target_repos=[
                        "eric847b/AI-Collaboration-Hub",
                        "eric847b/autonomous-github-agent",
                        "eric847b/zero-cost-wealth-playbook-tool",
                    ],
                )
                results.append({"task": task, "sync": sync})
                self.metrics["fleet_syncs"] += 1
            else:
                results.append({"task": task, "status": "skipped_unknown"})
        self.db.add_sequence(
            {"cycle": self.cycle_count, "tasks": tasks, "metrics": dict(self.metrics)},
            tags="orchestrator:cycle",
            modality="text",
            derives_from="run_orchestrated_cycle",
        )
        return results

    def evolution_summary(self) -> str:
        aga = self.last_aga or {}
        cur = self.last_currency or {}
        pick = self.last_roi_pick or {}
        return (
            f"cycle={self.cycle_count} "
            f"aga_roi={aga.get('roi_top_ref')} "
            f"currency={cur.get('top_experiment')}@{cur.get('top_score')} "
            f"eff_pri={pick.get('effective_priority_score')} "
            f"runway={cur.get('runway_weeks')} "
            f"metrics={self.metrics}"
        )

    def get_status(self) -> Dict[str, Any]:
        return {
            "cycle_count": self.cycle_count,
            "metrics": dict(self.metrics),
            "last_aga_ref": (self.last_aga or {}).get("roi_top_ref"),
            "last_currency": {
                "top_experiment": (self.last_currency or {}).get("top_experiment"),
                "top_score": (self.last_currency or {}).get("top_score"),
                "version": (self.last_currency or {}).get("version"),
                "runway_weeks": (self.last_currency or {}).get("runway_weeks"),
            },
            "last_roi_pick": {
                "top_experiment": (self.last_roi_pick or {}).get("top_experiment"),
                "effective_priority_score": (self.last_roi_pick or {}).get("effective_priority_score"),
                "runway_bias_factor": (self.last_roi_pick or {}).get("runway_bias_factor"),
            },
            "free_ai": self.last_free_ai_status,
        }

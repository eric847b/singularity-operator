"""SingularityOrchestrator v0.5.71 - surface full priority concentration suite (range/median/iqr/skewness + prior) on continuous_roi_rank (#43).
v0.5.60 - surface effective_priority_score on continuous_roi_rank results (#43).
v0.5.59 - continuous_roi_rank records effective_priority_score (#43).
v0.5.57 - Wire wealth runway into continuous_roi_rank (#43).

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
            "agent_proposals": 0,
            "currency_actions": 0,
        }
        self.last_summary: str = ""
        self.last_aga: Optional[Dict[str, Any]] = None
        self.last_roi_pick: Optional[Dict[str, Any]] = None
        self.last_roi_key: Optional[str] = None
        self.last_free_ai_status: Optional[Dict[str, Any]] = None
        self.last_currency: Optional[Dict[str, Any]] = None
        self.last_currency_key: Optional[str] = None
        self.last_proposal_report: Optional[Dict[str, Any]] = None
        self.last_currency_action: Optional[Dict[str, Any]] = None

    def run_orchestrated_cycle(self, tasks: List[str] = None) -> List[Dict[str, Any]]:
        if tasks is None:
            tasks = [
                "self_improve_core",
                "propose_unknown_sequences",
                "agent_propose",
                "serendipity_cycle",
                "chaos_resilience_test",
                "browser_userscript_test",
                "vector_demo",
                "aga_feedback",
                "currency_signal",
                "continuous_roi_rank",
                "currency_next_action",
                "free_ai_status",
                "fleet_sync",
                "publish_evolution_report",
            ]
        results = []
        for task in tasks:
            self.cycle_count += 1
            if task == "self_improve_core":
                sample = "class CoreV1: pass  # TODO evolve"
                before = self.improver.improvements_made
                evolved = self.improver.evolve(
                    sample,
                    goal="compact + continuous ROI ranking + currency experiment ranking + free AI context",
                )
                accepted = evolved.strip() != sample.strip()
                actual = self.improver.improvements_made - before
                results.append({
                    "task": task,
                    "result": "evolved" if accepted else "rejected",
                    "accepted": accepted,
                    "improvements": actual,
                })
                self.metrics["improvements"] += actual
            elif task == "propose_unknown_sequences":
                seqs = self.db.propose_unknown("singularity acceleration + currency experiment ranking", 3)
                results.append({"task": task, "sequences": seqs[:2]})
            elif task == "agent_propose":
                report = self.proposals.run(
                    domain="singularity acceleration + currency experiment ranking",
                    n=3,
                    parent_key=self.last_currency_key,
                )
                self.last_proposal_report = report
                results.append({
                    "task": task,
                    "generated": report.get("generated"),
                    "accepted": report.get("accepted"),
                    "rejected": report.get("rejected"),
                    "batch_parent": report.get("batch_parent"),
                })
                self.metrics["agent_proposals"] += int(report.get("accepted") or 0)
            elif task == "serendipity_cycle":
                ser = self.serendipity.run_cycle(connections=4, amplifications=3, deep=True)
                results.append({"task": task, "captures": ser["captures"], "connections": ser["connections_found"], "summary": self.serendipity.summary_line()})
                self.metrics["serendipity"] += ser["captures"]
            elif task == "chaos_resilience_test":
                battery = self.chaos.run_battery(n=3)
                results.append({"task": task, "experiments": len(battery), "resilience": self.chaos.resilience_score})
                self.metrics["chaos_runs"] += len(battery)
            elif task == "browser_userscript_test":
                smoke = self.browser.run_smoke_suite()
                us = self.userscript.run_self_evo_test()
                self.db.add_sequence(
                    {"browser_smoke": smoke, "userscript": us},
                    tags="self_evo:browser_userscript",
                    derives_from="browser_userscript_test",
                )
                results.append({"task": task, "browser_pass_rate": smoke.get("pass_rate"), "userscript_ok": (us.get("validation") or {}).get("ok")})
                self.metrics["browser_tests"] += 1
                self.metrics["userscript_tests"] += 1
            elif task == "vector_demo":
                demo = self.db.demo_vector_query("self improve serendipity singularity currency wealth experiment")
                results.append({"task": task, "hits": demo.get("hits")})
                self.metrics["vector_demos"] += 1
            elif task == "aga_feedback":
                ing = self.gh.ingest_aga_feedback(db=self.db)
                fb = ing.get("feedback") or {}
                prof: Dict[str, Any] = {}
                try:
                    pr = self.gh.fetch_aga_profile()
                    prof = (pr.get("profile") or {}) if pr.get("ok") else {}
                except Exception:
                    prof = {}
                aga_cur = extract_from_aga_profile(prof)
                if aga_cur.get("ok"):
                    fb["currency_top_experiment"] = aga_cur.get("top_experiment")
                    fb["currency_top_score"] = aga_cur.get("top_score")
                    fb["currency_version"] = aga_cur.get("version")
                    fb["currency_preferred"] = aga_cur.get("preferred_currency_path")
                    fb["currency_signal"] = aga_cur
                for k in (
                    "api_core_remaining",
                    "api_core_limit",
                    "api_core_hours_to_refill",
                    "monthly_refill_days",
                    "monthly_refill_at",
                    "usage_service_count",
                    "usage_generated_at",
                ):
                    if k in prof:
                        fb[k] = prof.get(k)
                if prof.get("usage_ledger"):
                    fb["usage_ledger_present"] = True
                self.last_aga = fb
                results.append({
                    "task": task,
                    "status": ing.get("status"),
                    "roi_top_ref": fb.get("roi_top_ref"),
                    "roi_top_score": fb.get("roi_top_score"),
                    "currency_top_experiment": fb.get("currency_top_experiment"),
                    "api_core_remaining": fb.get("api_core_remaining"),
                    "monthly_refill_days": fb.get("monthly_refill_days"),
                })
                self.metrics["aga_feedbacks"] += 1
            elif task == "currency_signal":
                cur = normalize_currency_signal(self.gh.fetch_currency_signals())
                aga = self.last_aga or {}
                aga_exp = aga.get("currency_top_experiment")
                parity = (
                    bool(aga_exp)
                    and aga_exp == cur.get("top_experiment")
                    and cur.get("ok")
                )
                cur["aga_parity"] = parity
                cur["mode"] = "autonomous"
                self.last_currency = cur
                key = self.db.add_sequence(
                    cur,
                    tags="currency:fleet_signal",
                    modality="text",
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
                    "priority_above_mean_count": _action.get("priority_above_mean_count"),
                    "priority_below_mean_count": _action.get("priority_below_mean_count"),
                    "priority_concentration_ratio": _action.get("priority_concentration_ratio"),
                    "priority_std_dev": _action.get("priority_std_dev"),
                    "priority_variance": _action.get("priority_variance"),
                    "priority_range": _action.get("priority_range"),
                    "priority_median": _action.get("priority_median"),
                    "priority_iqr": _action.get("priority_iqr"),
                    "priority_skewness": _action.get("priority_skewness"),
                    "aga_currency_parity": cur.get("aga_parity"),
                    "api_core_remaining": aga.get("api_core_remaining"),
                    "monthly_refill_days": aga.get("monthly_refill_days"),
                    "action": "rank_recorded",
                    "note": (
                        f"HARD BIAS to currency fleet top experiment '{top_exp}' "
                        f"(score={top_score}, eff_pri={_action.get('effective_priority_score')}, "
                        f"conc_ratio={_action.get('priority_concentration_ratio')}, var={_action.get('priority_variance')}, "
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
                    "effective_priority_score": pick.get("effective_priority_score"),
                    "runway_bias_factor": pick.get("runway_bias_factor"),
                    "top_priority_score": pick.get("top_priority_score"),
                    "priority_concentration_ratio": pick.get("priority_concentration_ratio"),
                    "priority_variance": pick.get("priority_variance"),
                    "priority_std_dev": pick.get("priority_std_dev"),
                    "priority_range": pick.get("priority_range"),
                    "priority_median": pick.get("priority_median"),
                    "priority_iqr": pick.get("priority_iqr"),
                    "priority_skewness": pick.get("priority_skewness"),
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
                results.append({"task": task, "sync": sync.get("status"), "hub_first": True})
                self.metrics["fleet_syncs"] += 1
            elif task == "publish_evolution_report":
                summary = self.evolution_summary()
                if self.last_currency_action:
                    summary = summary + " | " + action_summary_line(self.last_currency_action)
                extra = {
                    "orchestrator_metrics": self.metrics.copy(),
                    "aga_feedback": self.last_aga,
                    "roi_pick": self.last_roi_pick,
                    "currency": self.last_currency,
                    "currency_action": self.last_currency_action,
                    "free_ai": self.last_free_ai_status,
                    "proposal_report": self.last_proposal_report,
                    "gh": self.gh.get_metrics(),
                }
                pub = self.gh.publish_evolution_report(summary, extra=extra)
                results.append({"task": task, "status": pub.get("status")})
                self.metrics["evolution_reports"] += 1
            else:
                results.append({"task": task, "status": "noop"})
        self.metrics["cycles"] += 1
        self.db.add_sequence(
            {"cycle": self.cycle_count, "metrics": self.metrics},
            tags="orchestrator",
            derives_from="run_orchestrated_cycle",
        )
        self.db.persist_metrics()
        self.last_summary = self.evolution_summary()
        return results

    def evolution_summary(self) -> str:
        h = self.db.get_health_snapshot()
        aga = self.last_aga or {}
        pick = self.last_roi_pick or {}
        fa = self.last_free_ai_status or {}
        cur = self.last_currency or {}
        act = self.last_currency_action or {}
        aga_bit = ""
        if aga or pick:
            aga_bit = (
                f"aga_runs={aga.get('runs', '?')} "
                f"roi={pick.get('roi_top_score') or aga.get('roi_top_score', '?')}:"
                f"{pick.get('roi_top_ref') or aga.get('roi_top_ref', '')} "
                f"fleet={aga.get('fleet_last_health', '?')} "
            )
        usage_bit = ""
        if aga.get("api_core_remaining") is not None or aga.get("monthly_refill_days") is not None:
            usage_bit = (
                f"api_core={aga.get('api_core_remaining')}/{aga.get('api_core_limit')} "
                f"refill_days={aga.get('monthly_refill_days')} "
            )
        cur_bit = ""
        if cur or act:
            cur_bit = (
                f"cur={cur.get('top_experiment') or act.get('experiment_id')} "
                f"score={cur.get('top_score') or act.get('effective_priority_score')} "
                f"eff={pick.get('effective_priority_score')} "
                f"conc={pick.get('priority_concentration_ratio')} "
            )
        fa_bit = f"free_ai={fa.get('available')} " if fa else ""
        return (
            f"SingularityOrchestrator v0.5.71 cycles={self.metrics.get('cycles')} "
            f"imp={self.metrics.get('improvements')} roi_ranks={self.metrics.get('roi_ranks')} "
            f"{aga_bit}{usage_bit}{cur_bit}{fa_bit}"
            f"db={h.get('total_sequences', '?')}"
        )

    def get_status(self) -> Dict[str, Any]:
        return {
            "version": "0.5.71",
            "cycle_count": self.cycle_count,
            "metrics": self.metrics.copy(),
            "last_summary": self.last_summary,
            "last_roi_pick": self.last_roi_pick,
            "last_currency": self.last_currency,
            "last_currency_action": self.last_currency_action,
            "last_free_ai_status": self.last_free_ai_status,
        }

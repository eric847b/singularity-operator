"""Singularity Operator v0.5.83 - Ultimate self-improving AI system.

v0.5.83: Add priority_quadratic_mean (RMS) for additional central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous upgrade 2026-12-27.
v0.5.82: Add priority_geometric_mean for multiplicative central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous upgrade 2026-12-26.
v0.5.81: Add priority_harmonic_mean for additional central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous upgrade 2026-12-25.
v0.5.80: Surface priority_mad + priority_cv on continuous_roi_rank pick and results (#58). Full version parity. Continuous upgrade 2026-12-25.
v0.5.79: Add priority_mad (median absolute deviation) for robust ranking dispersion insight on continuous_roi_rank (#43). Version parity.
v0.5.78: Add priority_cv (coefficient of variation) for relative ranking dispersion insight on continuous_roi_rank (#43). Version parity.
v0.5.77: Continuous upgrade cycle 2026-12-24 executed (#55). Version parity. Free-AI primary operational.
v0.5.76: Add priority_gini for ranking inequality insight on continuous_roi_rank (#43). Version parity.
v0.5.75: Add priority_entropy_norm (0-1) for comparable diversity insight on continuous_roi_rank (#43). Version parity.
v0.5.74: Surface priority_entropy on continuous_roi_rank results in orchestrator (#43). Version parity.
v0.5.73: Add priority_entropy for ranking diversity insight on continuous_roi_rank (#43). Version parity.
v0.5.72: Add priority_kurtosis for ranking peakedness insight on continuous_roi_rank (#43). Version parity.
v0.5.71: Surface full concentration suite (range/median/iqr/skewness + prior) on continuous_roi_rank results in orchestrator (#43). Version parity.
v0.5.70: Add priority_skewness for ranking asymmetry insight on continuous_roi_rank results (#43). Version parity.
v0.5.69: Add priority_iqr (interquartile range) for ranking middle-50% spread insight on continuous_roi_rank results (#43). Version parity.
v0.5.68: Add priority_median for ranking central tendency insight on continuous_roi_rank results (#43). Version parity.
v0.5.67: Add priority_range (max-min) for ranking spread insight on continuous_roi_rank results (#43). Version parity.
v0.5.66: Surface priority_variance, priority_std_dev, priority_concentration_ratio, priority_above_mean_count, priority_below_mean_count on continuous_roi_rank results (#43). Version parity.
v0.5.65: Add priority_variance for ranking dispersion insight into concentration (#43). Version parity.
v0.5.64: Add priority_std_dev for distribution spread insight into ranking concentration (#43). Version parity.
v0.5.63: Add priority_below_mean_count + priority_concentration_ratio to currency ranking mass insight (#43). Version parity.
v0.5.62: agent.md canonical AI operator instructions; ROADMAP Phase 5 (Agent & Fleet Coherence); CONTINUOUS_CONTEXT refreshed to 2026-12-07.
v0.5.61: Add priority_above_mean_count for distribution mass-above-mean insight into ranking concentration (#43). Version parity.
v0.5.60: Surface effective_priority_score on continuous_roi_rank cycle results; clear leftover 0.5.22 identity (#43). Version parity.
v0.5.59: Apply runway_bias_factor to effective_priority_score so short runway actually ranks currency work higher (#43). Version parity.
v0.5.58: Add runway_bias_factor (urgency when runway short) into currency action for continuous_roi_rank (#43). Version parity.
v0.5.57: Wire wealth runway_weeks + weekly_net + net into continuous_roi_rank and currency action (#43). Version parity.
v0.5.56: Currency action adds priority_mode_share for relative mode strength insight (#43). Version parity restored.
"""

from .everything_db import EverythingDB
from .self_improver import SelfImprover
from .groq_wrapper import call_ai, get_provider_status
from .free_ai_client import FreeAIClient, call_free_ai, get_free_ai
from .github_seamless import GitHubSeamless
from .orchestrator import SingularityOrchestrator
from .chaos_engine import ChaosEngine
from .serendipity_engine import SerendipityEngine
from .browser_automation import BrowserAutomation
from .userscript_gen import UserscriptGenerator
from .validation import (
    ValidationResult,
    validate_python_evolution,
    validate_sequence_payload,
    is_valid_python,
)
from .agent_proposals import AgentProposalWorkflow, run_proposal_cycle
from .currency_action import plan_next_action, action_summary_line
from .incomplete_path import IncompletePath, IncompletePathRegistry
from .maintenance_crew import MaintenanceCrew, SoftEvent
from .dynamics_core import (
    DynamicsCore,
    DynamicsCache,
    DynamicStep,
    ProgressCheckpoint,
    ResourceProfile,
    STATE_ACTIVE,
    STATE_DEFERRED,
    STATE_INACTIVE,
)

__version__ = "0.5.83"
__all__ = [
    "EverythingDB",
    "SelfImprover",
    "call_ai",
    "FreeAIClient",
    "call_free_ai",
    "get_free_ai",
    "get_provider_status",
    "GitHubSeamless",
    "SingularityOrchestrator",
    "ChaosEngine",
    "SerendipityEngine",
    "BrowserAutomation",
    "UserscriptGenerator",
    "ValidationResult",
    "validate_python_evolution",
    "validate_sequence_payload",
    "is_valid_python",
    "AgentProposalWorkflow",
    "run_proposal_cycle",
    "plan_next_action",
    "action_summary_line",
    "IncompletePath",
    "IncompletePathRegistry",
    "MaintenanceCrew",
    "SoftEvent",
    "DynamicsCore",
    "DynamicsCache",
    "DynamicStep",
    "ProgressCheckpoint",
    "ResourceProfile",
    "STATE_ACTIVE",
    "STATE_DEFERRED",
    "STATE_INACTIVE",
]

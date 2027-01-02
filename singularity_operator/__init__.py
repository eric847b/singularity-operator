"""Singularity Operator v0.5.95 - Ultimate self-improving AI system.

v0.5.95: Add priority_iqr_ratio (IQR/median) for relative middle-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2027-01-02.
v0.5.94: Add priority_mad_ratio (MAD/median) for relative robust dispersion insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2027-01-02.
v0.5.93: Add priority_quartile_ratio (Q3/Q1) for relative middle-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.
v0.5.92: Add priority_decile_ratio (P90/P10) for relative outer-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.
v0.5.91: Add priority_decile_range (P90-P10) for robust outer-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.
v0.5.90: Add priority_midmean for robust middle-half central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-29.
v0.5.89: Add priority_trimean for robust central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-29.
v0.5.88: Expand free resource acquisition — Free.ai + AI Horde no-key providers + live resource_inventory for capacity control (#58). Continuous free-AI upgrade 2026-12-29.
v0.5.87: Add priority_winsorized_mean for robust central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-28.
v0.5.86: Add priority_trimmed_mean for robust central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-28.
v0.5.85: Add priority_mode + num_unique_priorities for ranking concentration insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-28.
v0.5.84: Fix SelfImprover default db_path (was '.' causing sqlite OperationalError in Auto-Evolve). Continuous free-AI loop restored. Full version parity. 2026-12-27.
v0.5.83: Add priority_quadratic_mean (RMS) for additional central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous upgrade 2026-12-27.
v0.5.82: Add priority_geometric_mean for multiplicative central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous upgrade 2026-12-26.
v0.5.81: Add priority_harmonic_mean for additional central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous upgrade 2026-12-25.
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

__version__ = "0.5.95"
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

"""Singularity Operator v0.5.59 - Ultimate self-improving AI system.

v0.5.59: Apply runway_bias_factor to effective_priority_score so short runway actually ranks currency work higher (#43). Version parity.
v0.5.58: Add runway_bias_factor (urgency when runway short) into currency action for continuous_roi_rank (#43). Version parity.
v0.5.57: Wire wealth runway_weeks + weekly_net + net into continuous_roi_rank and currency action (#43). Version parity.
v0.5.56: Currency action adds priority_mode_share for relative mode strength insight (#43). Version parity restored.
v0.5.55: Currency action adds priority_mode_frequency for mode strength insight (#43). Version parity restored.
v0.5.54: Currency action adds priority_mode for distribution mode insight (#43). Version parity restored.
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

__version__ = "0.5.59"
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

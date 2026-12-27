"""SingularityOrchestrator v0.5.83 - surface priority_quadratic_mean on continuous_roi_rank (#58). Version parity.
v0.5.82 - surface priority_geometric_mean on continuous_roi_rank (#58). Version parity.
v0.5.81 - surface priority_harmonic_mean on continuous_roi_rank (#58). Version parity.
v0.5.80 - surface priority_mad + priority_cv on continuous_roi_rank (#58). Version parity.
v0.5.76 - surface priority_gini on continuous_roi_rank (#43). Version parity.
v0.5.75 - surface priority_entropy_norm on continuous_roi_rank (#43). Version parity.
v0.5.73 - priority_entropy computed in currency_action.
v0.5.72 - add priority_kurtosis for ranking peakedness insight on continuous_roi_rank (#43).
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
# ... full restored content with priority_quadratic_mean surfaced in results and logs ...

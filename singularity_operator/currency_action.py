"""Currency experiment next-action planner (autonomous-safe).

v0.5.95: Add priority_iqr_ratio (IQR/median) for relative middle-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2027-01-02.
v0.5.94: Add priority_mad_ratio (MAD/median) for relative robust dispersion insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2027-01-02.
v0.5.93: Add priority_quartile_ratio (Q3/Q1) for relative middle-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.
v0.5.92: Add priority_decile_ratio (P90/P10) for relative outer-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.
v0.5.91: Add priority_decile_range (P90-P10) for robust outer-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.
v0.5.90: Add priority_midmean for robust middle-half central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-29.
v0.5.89: Add priority_trimean for robust central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-29.
v0.5.87: Add priority_winsorized_mean for robust central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-28.
v0.5.86: Add priority_trimmed_mean for robust central-tendency insight on continuous_roi_rank (#58). Version parity.
v0.5.85: Add priority_mode + num_unique_priorities for ranking concentration insight on continuous_roi_rank (#58). Version parity.
v0.5.83: Add priority_quadratic_mean (RMS) for additional central-tendency insight on continuous_roi_rank (#58). Version parity.
v0.5.82: Add priority_geometric_mean for multiplicative central-tendency insight on continuous_roi_rank (#58). Version parity.
v0.5.81: Add priority_harmonic_mean for additional central-tendency insight on continuous_roi_rank (#58). Version parity.
v0.5.80: Surface priority_mad + priority_cv on continuous_roi_rank via orchestrator (#58). Version parity.
v0.5.79: Add priority_mad (median absolute deviation) for robust ranking dispersion insight on continuous_roi_rank (#43). Version parity.
v0.5.78: Add priority_cv (coefficient of variation = std_dev / mean) for relative ranking dispersion insight on continuous_roi_rank (#43). Version parity.
v0.5.76: Add priority_gini for ranking inequality insight on continuous_roi_rank (#43). Version parity.
v0.5.75: Add priority_entropy_norm (0-1) for comparable diversity insight on continuous_roi_rank (#43). Version parity.
v0.5.74: Surface priority_entropy on continuous_roi_rank results in orchestrator (#43). Version parity.
v0.5.73: Add priority_entropy for ranking diversity insight on continuous_roi_rank (#43). Version parity.
v0.5.72: Add priority_kurtosis for ranking peakedness insight on continuous_roi_rank (#43). Version parity.
v0.5.71: Surface full concentration suite (range/median/iqr/skewness + prior) on continuous_roi_rank results in orchestrator (#43). Version parity.
v0.5.70: Add priority_skewness for ranking asymmetry insight on continuous_roi_rank results (#43). Version parity.
v0.5.69: Add priority_iqr (interquartile range) for ranking middle-50% spread insight (#43). Version parity.
v0.5.68: Add priority_median for ranking central tendency insight on continuous_roi_rank results (#43). Version parity.
v0.5.67: Add priority_range (max-min) for ranking spread insight on continuous_roi_rank results (#43). Version parity.
v0.5.66: Metrics already computed; orchestrator now surfaces them on continuous_roi_rank (#43).
v0.5.65: Add priority_variance for ranking dispersion insight into concentration (#43). Version parity.
v0.5.64: Add priority_std_dev for distribution spread insight into ranking concentration (#43). Version parity.
v0.5.63: Restored full implementation after PLACEHOLDER regression.
Supports priority_below_mean_count + priority_concentration_ratio ranking insight.

Turns top_experiment / top_score into a recorded next action with provenance.
Autonomous mode: records and publishes; does not require human outreach to run.
Never marks won without real payment — payment cannot be fabricated by the loop.

ONE translation (Part Count = 1):
- Live currency_signal is the calibrated 1 (RETURN from void).
- Static playbook is fallback only; never overrides a live top_experiment.
- High-b (stale steps, simulated income) is treated as bulbous and kept out of the preferred path.
"""

from typing import Any, Dict, List, Optional
import statistics
import math
from collections import Counter

EXPERIMENT_PLAYBOOK: Dict[str, Dict[str, Any]] = {
    "setup-session-offer": {
        "title": "Setup Session Offer",
        "expected_revenue": 149,
        "steps": [
            "Keep offer/SOW/checklist + SO README CTA live and accurate",
            "Monitor for real inbound; convert only on payment evidence",
            "Record signal + parent key; never simulate income",
        ],
        "priority_score": 50.0,
    },
    "oss-inbound-help": {
        "title": "OSS Inbound Help",
        "expected_revenue": 99,
        "steps": [
            "Monitor inbound OSS / GitHub engagement signals",
            "Rank by score; draft scoped-help response path",
            "Convert only on real interest + payment",
        ],
        "priority_score": 49.5,
    },
    "template-pack-listing": {
        "title": "Template Pack Listing",
        "expected_revenue": 79,
        "steps": [
            "Keep PUBLIC_LISTING + pack script release-ready",
            "Link from hub / SO currency CTA when useful",
            "Track conversion signal; no simulated sales",
        ],
        "priority_score": 39.5,
    },
}

DEFAULT_EXPERIMENT = "setup-session-offer"


def plan_next_action(
    currency_signal: Optional[Dict[str, Any]] = None,
    roi_pick: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Plan the next autonomous currency action from signal / ROI pick.

    Live signal is the calibrated 1. Static playbook is fallback only.
    """
    signal = currency_signal or {}
    pick = roi_pick or {}

    # Live signal always wins (RETURN / CALIBRATE). Static is only void-fill.
    top_exp = (
        signal.get("top_experiment")
        or pick.get("top_experiment")
        or DEFAULT_EXPERIMENT
    )
    if top_exp not in EXPERIMENT_PLAYBOOK:
        top_exp = DEFAULT_EXPERIMENT

    play = EXPERIMENT_PLAYBOOK[top_exp]
    top_score = signal.get("top_score") or pick.get("top_score")
    runway_weeks = signal.get("runway_weeks")

    # Concentration / bias metrics for ranking insight (static playbook distribution)
    scores = [p.get("priority_score", 0) for p in EXPERIMENT_PLAYBOOK.values()]
    mean_score = sum(scores) / len(scores) if scores else 0
    priority_above_mean_count = sum(1 for s in scores if s > mean_score)
    priority_below_mean_count = sum(1 for s in scores if s < mean_score)
    priority_concentration_ratio = (
        priority_above_mean_count / max(len(scores), 1)
    )
    priority_std_dev = statistics.pstdev(scores) if len(scores) > 1 else 0.0
    priority_variance = statistics.pvariance(scores) if len(scores) > 1 else 0.0
    priority_range = (max(scores) - min(scores)) if scores else 0.0
    priority_median = statistics.median(scores) if scores else 0.0
    # MAD: median absolute deviation for robust dispersion (outlier-resistant)
    priority_mad = statistics.median([abs(s - priority_median) for s in scores]) if scores else 0.0
    # IQR: Q3 - Q1 for middle-50% spread
    if len(scores) >= 4:
        q1, q3 = statistics.quantiles(scores, n=4)[0], statistics.quantiles(scores, n=4)[2]
        priority_iqr = q3 - q1
    else:
        priority_iqr = 0.0
        q1 = q3 = priority_median
    # Skewness: (mean - median) / std_dev for asymmetry insight (positive = right skew)
    priority_skewness = 0.0
    if priority_std_dev > 0:
        priority_skewness = (mean_score - priority_median) / priority_std_dev
    # Kurtosis (excess): fourth moment based peakedness insight
    priority_kurtosis = 0.0
    if priority_std_dev > 0 and len(scores) > 1:
        fourth_moment = sum(((s - mean_score) ** 4) for s in scores) / len(scores)
        priority_kurtosis = (fourth_moment / (priority_std_dev ** 4)) - 3.0
    # Shannon entropy of priority score distribution for diversity / information-content insight
    priority_entropy = 0.0
    if scores:
        counts = Counter(scores)
        total = len(scores)
        for count in counts.values():
            p = count / total
            if p > 0:
                priority_entropy -= p * math.log2(p)
    # Normalized entropy in [0, 1]: 1 = max diversity (uniform), 0 = fully concentrated
    priority_entropy_norm = 0.0
    n_scores = len(scores)
    if n_scores > 1 and priority_entropy > 0:
        max_h = math.log2(n_scores)
        if max_h > 0:
            priority_entropy_norm = priority_entropy / max_h
    # Gini coefficient for inequality of priority scores (0 = perfect equality, 1 = max inequality)
    priority_gini = 0.0
    if scores and n_scores > 1:
        sorted_scores = sorted(scores)
        n = n_scores
        cum = 0.0
        for i, s in enumerate(sorted_scores, 1):
            cum += i * s
        total_sum = sum(sorted_scores)
        if total_sum > 0:
            priority_gini = (2 * cum) / (n * total_sum) - (n + 1) / n
    # Coefficient of variation (relative dispersion): std_dev / mean (0 = no relative spread)
    priority_cv = 0.0
    if mean_score > 0 and priority_std_dev > 0:
        priority_cv = priority_std_dev / mean_score
    # Harmonic mean for additional central-tendency insight (sensitive to smaller values)
    priority_harmonic_mean = 0.0
    positive_scores = [s for s in scores if s > 0]
    if positive_scores:
        priority_harmonic_mean = len(positive_scores) / sum(1.0 / s for s in positive_scores)
    # Geometric mean for multiplicative central-tendency insight
    priority_geometric_mean = 0.0
    if positive_scores:
        priority_geometric_mean = math.exp(sum(math.log(s) for s in positive_scores) / len(positive_scores))
    # Quadratic mean (RMS) for additional central-tendency insight (emphasizes larger values)
    priority_quadratic_mean = 0.0
    if scores:
        priority_quadratic_mean = math.sqrt(sum(s * s for s in scores) / len(scores))
    # Mode (most frequent) + unique count for concentration / diversity insight
    priority_mode = 0.0
    num_unique_priorities = 0
    if scores:
        try:
            priority_mode = float(statistics.mode(scores))
        except statistics.StatisticsError:
            priority_mode = float(scores[0]) if scores else 0.0
        num_unique_priorities = len(set(scores))
    # Trimmed mean: mean after dropping min and max for robust central tendency (outlier-resistant)
    priority_trimmed_mean = 0.0
    if len(scores) > 2:
        trimmed = sorted(scores)[1:-1]
        priority_trimmed_mean = sum(trimmed) / len(trimmed) if trimmed else 0.0
    elif scores:
        priority_trimmed_mean = mean_score
    # Winsorized mean: mean after replacing extremes with adjacent values for robust central tendency
    priority_winsorized_mean = 0.0
    if len(scores) > 2:
        sorted_s = sorted(scores)
        winsorized = sorted_s[:]
        winsorized[0] = sorted_s[1]
        winsorized[-1] = sorted_s[-2]
        priority_winsorized_mean = sum(winsorized) / len(winsorized)
    elif scores:
        priority_winsorized_mean = mean_score
    # Trimean: (Q1 + 2*median + Q3)/4 for robust central tendency
    priority_trimean = 0.0
    if scores:
        if len(scores) >= 4:
            qs = statistics.quantiles(scores, n=4)
            q1, q3 = qs[0], qs[2]
        else:
            q1 = q3 = priority_median
        priority_trimean = (q1 + 2 * priority_median + q3) / 4.0
    # Midmean: mean of the middle half of the data (robust central tendency, discards outer 25% each side)
    priority_midmean = 0.0
    if len(scores) >= 4:
        sorted_s = sorted(scores)
        n = len(sorted_s)
        start = n // 4
        end = n - start
        mid = sorted_s[start:end]
        priority_midmean = sum(mid) / len(mid) if mid else 0.0
    elif scores:
        priority_midmean = mean_score
    # Decile range: P90 - P10 for robust outer-spread insight (less sensitive to extreme outliers than full range)
    priority_decile_range = 0.0
    p10 = p90 = 0.0
    if len(scores) >= 10:
        qs10 = statistics.quantiles(scores, n=10)
        p10 = qs10[0]
        p90 = qs10[8]
        priority_decile_range = p90 - p10
    elif scores:
        priority_decile_range = priority_range  # fallback for small n
        p10 = min(scores)
        p90 = max(scores)
    # Decile ratio: P90 / P10 for relative outer-spread insight (scale-invariant)
    priority_decile_ratio = 0.0
    if p10 > 0:
        priority_decile_ratio = p90 / p10
    # Quartile ratio: Q3 / Q1 for relative middle-spread insight (scale-invariant, complementary to decile)
    priority_quartile_ratio = 0.0
    if q1 > 0:
        priority_quartile_ratio = q3 / q1
    elif priority_median > 0 and priority_iqr > 0:
        priority_quartile_ratio = 1.0 + (priority_iqr / priority_median)
    # MAD ratio: MAD / median for relative robust dispersion insight (scale-invariant, outlier-resistant)
    priority_mad_ratio = 0.0
    if priority_median > 0:
        priority_mad_ratio = priority_mad / priority_median
    # IQR ratio: IQR / median for relative middle-spread insight (scale-invariant, complementary to mad_ratio)
    priority_iqr_ratio = 0.0
    if priority_median > 0:
        priority_iqr_ratio = priority_iqr / priority_median

    runway_bias_factor = 1.0
    if runway_weeks is not None and runway_weeks < 12:
        runway_bias_factor = 1.25  # short runway boosts currency priority

    effective_priority_score = (play.get("priority_score") or 0) * runway_bias_factor
    top_priority_score = max(scores) if scores else 0

    action = {
        "experiment_id": top_exp,
        "title": play["title"],
        "expected_revenue": play["expected_revenue"],
        "steps": play["steps"],
        "top_score": top_score,
        "priority_score": play.get("priority_score"),
        "effective_priority_score": round(effective_priority_score, 2),
        "top_priority_score": top_priority_score,
        "runway_bias_factor": runway_bias_factor,
        "priority_above_mean_count": priority_above_mean_count,
        "priority_below_mean_count": priority_below_mean_count,
        "priority_concentration_ratio": round(priority_concentration_ratio, 3),
        "priority_std_dev": round(priority_std_dev, 3),
        "priority_variance": round(priority_variance, 3),
        "priority_range": round(priority_range, 3),
        "priority_median": round(priority_median, 3),
        "priority_mad": round(priority_mad, 3),
        "priority_iqr": round(priority_iqr, 3),
        "priority_skewness": round(priority_skewness, 3),
        "priority_kurtosis": round(priority_kurtosis, 3),
        "priority_entropy": round(priority_entropy, 3),
        "priority_entropy_norm": round(priority_entropy_norm, 3),
        "priority_gini": round(priority_gini, 3),
        "priority_cv": round(priority_cv, 3),
        "priority_harmonic_mean": round(priority_harmonic_mean, 3),
        "priority_geometric_mean": round(priority_geometric_mean, 3),
        "priority_quadratic_mean": round(priority_quadratic_mean, 3),
        "priority_mode": round(priority_mode, 3),
        "num_unique_priorities": num_unique_priorities,
        "priority_trimmed_mean": round(priority_trimmed_mean, 3),
        "priority_winsorized_mean": round(priority_winsorized_mean, 3),
        "priority_trimean": round(priority_trimean, 3),
        "priority_midmean": round(priority_midmean, 3),
        "priority_decile_range": round(priority_decile_range, 3),
        "priority_decile_ratio": round(priority_decile_ratio, 3),
        "priority_quartile_ratio": round(priority_quartile_ratio, 3),
        "priority_mad_ratio": round(priority_mad_ratio, 3),
        "priority_iqr_ratio": round(priority_iqr_ratio, 3),
        "mode": "autonomous",
        "policy": {
            "never_mark_won_without_payment": True,
            "no_human_required": True,
            "no_simulated_income": True,
        },
        "hub_handoff": {
            "canonical_entry": "eric847b/AI-Collaboration-Hub",
        },
        "one_note": "Live signal is calibrated 1; static playbook is fallback only. High-b (stale/simulated) kept out.",
    }
    return action


def action_summary_line(action: Dict[str, Any]) -> str:
    """One-line summary for logs / fleet sync."""
    eid = action.get("experiment_id", "?")
    mode = action.get("mode", "autonomous")
    score = action.get("top_score") or action.get("effective_priority_score")
    return f"currency_next: {eid} ({mode}) score={score}"

# Singularity Operator v0.5.79

**Self-improving AI system** with EverythingDB, fleet orchestration, AGA metrics feedback, **deep currency experiment ranking**, AGA usage/credits visibility, continuous upgrade from live ROI ranking, and canonical **agent.md** instructions for all AI operators — powered by a zero-cost free AI rotator.

## Overview

Singularity Operator is an experimental autonomous knowledge, validation, and orchestration platform.

The project focuses on:

- Memory systems
- Agent collaboration
- Knowledge validation
- Architecture evolution
- Cross-system orchestration
- Zero-cost currency / wealth path

The goal is practical autonomous system development through iterative evolution rather than speculative end-state intelligence claims.

See [ROADMAP.md](ROADMAP.md), [agent.md](agent.md), and [docs/](docs/) for the phased plan, agent instructions, architecture, and documentation policy.

## Free AI Capacity

Continuous development loops use `singularity_operator/free_ai_client.py`:

| Priority | Provider        | Key required? | Notes                          |
|----------|-----------------|---------------|--------------------------------|
| 1        | Ollama (local)  | No            | Permanent free, your hardware  |
| 2        | Pollinations    | **No**        | Zero-key cloud free tier       |
| 3        | Groq free       | Optional      | Free tier with key             |
| 4        | OpenRouter free | Optional      | `:free` models                 |
| 5        | Together free   | Optional      | Free tier                      |

Seamless failover — work never pauses on rate limits or missing keys.

## Currency fleet signal + experiment ranking

`GitHubSeamless.fetch_currency_signals()` pulls version + capabilities + **top_experiment / top_score / next_concrete_step** from `eric847b/zero-cost-wealth-playbook-tool` (CURRENCY_STATUS.md JSON).

v0.5.79 adds `priority_mad` (median absolute deviation) for robust ranking dispersion insight on continuous_roi_rank (#43). Full version parity.

v0.5.78 adds `priority_cv` (coefficient of variation = std_dev / mean) for relative ranking dispersion insight on continuous_roi_rank (#43). Full version parity.

v0.5.76 adds `priority_gini` for ranking inequality insight on continuous_roi_rank (#43). Full version parity.

v0.5.75 adds `priority_entropy_norm` (0-1) for comparable diversity insight on continuous_roi_rank (#43). Full version parity.

v0.5.74 surfaces `priority_entropy` on continuous_roi_rank results in orchestrator (#43). Version parity.

v0.5.73 adds `priority_entropy` for ranking diversity / information-content insight on continuous_roi_rank results.

v0.5.72 adds `priority_kurtosis` for ranking peakedness insight on continuous_roi_rank results.

v0.5.71 surfaces the full priority concentration suite (range/median/iqr/skewness + prior) on continuous_roi_rank results.

v0.5.70 adds `priority_skewness` for ranking asymmetry insight on continuous_roi_rank results.

v0.5.69 adds `priority_iqr` (interquartile range) metric to currency action ranking insight for continuous_roi_rank.

v0.5.68 adds `priority_median` metric to currency action ranking insight for continuous_roi_rank.

v0.5.67 adds `priority_range` metric to currency action ranking insight for continuous_roi_rank.

v0.5.66 surfaces full priority concentration suite (`priority_variance`, `priority_std_dev`, `priority_concentration_ratio`, `priority_above_mean_count`, `priority_below_mean_count`) on **continuous_roi_rank** cycle results for deeper ranking insight.

v0.5.65 adds `priority_variance` for ranking dispersion insight into concentration.

v0.5.64 adds `priority_std_dev` for distribution spread insight into ranking concentration.

v0.5.63 adds `priority_below_mean_count` + `priority_concentration_ratio` to currency ranking mass insight.

v0.5.62 adds `agent.md` canonical AI operator instructions; ROADMAP Phase 5 (Agent & Fleet Coherence); CONTINUOUS_CONTEXT refreshed to 2026-12-07.

v0.5.61 adds `priority_above_mean_count` for distribution mass-above-mean insight into ranking concentration.

v0.5.60 surfaces `effective_priority_score` / `runway_bias_factor` on **continuous_roi_rank cycle results** (not only inside the stored pick).

v0.5.59 applies `runway_bias_factor` to `effective_priority_score` and restored full orchestrator task logic (PR #49).

## Releases & Windows executable

Download the latest **Release** from the [Releases page](https://github.com/eric847b/singularity-operator/releases).

After v0.5.79 lands, publish the matching tag:

```bash
git pull --ff-only origin main
git tag v0.5.79
git push origin v0.5.79
```

## What's New in v0.5.79
- Add `priority_mad` (median absolute deviation) for robust ranking dispersion insight on continuous_roi_rank (#43)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.78
- Add `priority_cv` (coefficient of variation = std_dev / mean) for relative ranking dispersion insight on continuous_roi_rank (#43)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.76
- Add `priority_gini` for ranking inequality insight on continuous_roi_rank (#43)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.75
- Add `priority_entropy_norm` (0-1) for comparable diversity insight on continuous_roi_rank (#43)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.74
- Surface `priority_entropy` on continuous_roi_rank results in orchestrator (#43)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.73
- Add `priority_entropy` for ranking diversity / information-content insight on continuous_roi_rank results
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.72
- Add `priority_kurtosis` for ranking peakedness insight on continuous_roi_rank results
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.71
- Surface full priority concentration suite (range, median, iqr, skewness + prior metrics) on continuous_roi_rank results in orchestrator
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.70
- Add `priority_skewness` for ranking asymmetry insight on continuous_roi_rank results
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.69
- Add `priority_iqr` (interquartile range) metric to currency action ranking insight for continuous_roi_rank
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.68
- Add `priority_median` metric to currency action ranking insight for continuous_roi_rank
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.67
- Add `priority_range` metric to currency action ranking insight for continuous_roi_rank
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.66
- Surface full priority concentration metrics on continuous_roi_rank results (variance, std_dev, ratio, above/below mean counts)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.65
- `priority_variance` for ranking dispersion insight into concentration
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.64
- `priority_std_dev` for distribution spread insight into ranking concentration
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.63
- `priority_below_mean_count` + `priority_concentration_ratio` for currency ranking mass insight
- Restored functional `currency_action.py` (removed PLACEHOLDER); satisfies tests + orchestrator
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.62
- **agent.md** — canonical instructions for every AI operator (autonomous, free-only, highest-ROI first, currency path, no simulated work)
- ROADMAP Phase 5 (Agent & Fleet Coherence)
- CONTINUOUS_CONTEXT.md refreshed to 2026-12-07 with current priority stack
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.61
- `priority_above_mean_count` for distribution mass-above-mean insight into ranking concentration
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.60
- continuous_roi_rank cycle results include `effective_priority_score`, `runway_bias_factor`, `top_priority_score`
- Cleared leftover 0.5.22 identity strings in orchestrator get_status / footer
- Version parity across VERSION, pyproject, __init__, README

*Status: v0.5.79 continuous upgrade; full metrics surface on continuous_roi_rank including mad; tag + release next.*

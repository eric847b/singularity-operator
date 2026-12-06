# Singularity Operator v0.5.61

**Self-improving AI system** with EverythingDB, fleet orchestration, AGA metrics feedback, **deep currency experiment ranking**, AGA usage/credits visibility, and continuous upgrade from live ROI ranking — powered by a zero-cost free AI rotator.

## Overview

Singularity Operator is an experimental autonomous knowledge, validation, and orchestration platform.

The project focuses on:

- Memory systems
- Agent collaboration
- Knowledge validation
- Architecture evolution
- Cross-system orchestration

The goal is practical autonomous system development through iterative evolution rather than speculative end-state intelligence claims.

See [ROADMAP.md](ROADMAP.md) and [docs/](docs/) for the phased plan, architecture, and documentation policy.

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

v0.5.61 adds `priority_above_mean_count` for distribution mass-above-mean insight into ranking concentration.

v0.5.60 surfaces `effective_priority_score` / `runway_bias_factor` on **continuous_roi_rank cycle results** (not only inside the stored pick).

v0.5.59 applies `runway_bias_factor` to `effective_priority_score` and restored full orchestrator task logic (PR #49).

## Releases & Windows executable

Download the latest **Release** from the [Releases page](https://github.com/eric847b/singularity-operator/releases).

After v0.5.61 lands, publish the matching tag:

```bash
git pull --ff-only origin main
git tag v0.5.61
git push origin v0.5.61
```

## What's New in v0.5.61
- `priority_above_mean_count` for distribution mass-above-mean insight into ranking concentration
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

## What's New in v0.5.60
- continuous_roi_rank cycle results include `effective_priority_score`, `runway_bias_factor`, `top_priority_score`
- Cleared leftover 0.5.22 identity strings in orchestrator get_status / footer
- Version parity across VERSION, pyproject, __init__, README

## What's New in v0.5.59
- `effective_priority_score = top_priority_score * runway_bias_factor`
- Full orchestrator restore (PR #49); Release published with Windows executables + wheel/sdist

*Status: v0.5.61 continuous upgrade; tag after CI.*

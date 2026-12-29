# Singularity Operator v0.5.87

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

v0.5.87: Add priority_winsorized_mean for robust central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-28.

v0.5.86: Add priority_trimmed_mean for robust central-tendency insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-28.

v0.5.85: Add priority_mode + num_unique_priorities for ranking concentration insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-28.

v0.5.84: Fix SelfImprover default db_path (was '.' causing sqlite OperationalError in Auto-Evolve). Continuous free-AI loop restored. Full version parity. 2026-12-27.

v0.5.83 adds `priority_quadratic_mean` (RMS) for additional central-tendency insight on continuous_roi_rank (#58). Full version parity.

v0.5.82 adds `priority_geometric_mean` for multiplicative central-tendency insight on continuous_roi_rank (#58). Full version parity.

v0.5.81 adds `priority_harmonic_mean` for additional central-tendency insight on continuous_roi_rank (#58). Full version parity.

## Releases & Windows executable

Download the latest **Release** from the [Releases page](https://github.com/eric847b/singularity-operator/releases).

After v0.5.87 lands, publish the matching tag:

```bash
git pull --ff-only origin main
git tag v0.5.87
git push origin v0.5.87
```

## What's New in v0.5.87
- Add `priority_winsorized_mean` for robust central-tendency insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator

## What's New in v0.5.86
- Add `priority_trimmed_mean` for robust central-tendency insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator

## What's New in v0.5.85
- Add `priority_mode` + `num_unique_priorities` for ranking concentration insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator

## What's New in v0.5.84
- Fix SelfImprover default db_path to everything.db (was directory '.' causing sqlite OperationalError in Auto-Evolve)
- Continuous free-AI loop restored
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator

*Status: v0.5.87 continuous upgrade; priority concentration metrics + full parity; tag + release next.*

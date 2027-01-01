# Singularity Operator v0.5.93

**Self-improving AI system** with EverythingDB, fleet orchestration, AGA metrics feedback, **deep currency experiment ranking**, AGA usage/credits visibility, continuous upgrade from live ROI ranking, and canonical **agent.md** instructions for all AI operators — powered by a zero-cost free AI rotator with **live free-resource inventory**.

## Overview

Singularity Operator is an experimental autonomous knowledge, validation, and orchestration platform.

The project focuses on:

- Memory systems
- Agent collaboration
- Knowledge validation
- Architecture evolution
- Cross-system orchestration
- Zero-cost currency / wealth path
- Free resource acquisition, utilization, and control

The goal is practical autonomous system development through iterative evolution rather than speculative end-state intelligence claims.

See [ROADMAP.md](ROADMAP.md), [agent.md](agent.md), and [docs/](docs/) for the phased plan, agent instructions, architecture, and documentation policy.

## Currency Path (preferred)

Live ranked experiment from the fleet currency signal:

**Cashflow Setup Session — $149 (45–60 min)**  
Offline ledger + runway + one ranked experiment. Same-day report. No subscriptions, no bank APIs.

→ **[Client-facing offer page](https://github.com/eric847b/zero-cost-wealth-playbook-tool/blob/main/templates/setup_session_offer.md)**  
→ Full toolkit: [eric847b/zero-cost-wealth-playbook-tool](https://github.com/eric847b/zero-cost-wealth-playbook-tool) (v1.0.8)  
→ Windows EXEs + client pack: [Releases](https://github.com/eric847b/zero-cost-wealth-playbook-tool/releases/tag/v1.0.8)

Signal is machine-readable via `GitHubSeamless.fetch_currency_signals()` → `continuous_roi_rank`. Never simulate income; ledger only after real payment.

## Free AI Capacity (v0.5.88+)

Continuous development loops use `singularity_operator/free_ai_client.py` with live `resource_inventory()`:

| Priority | Provider        | Key required? | Notes                          |
|----------|-----------------|---------------|--------------------------------|
| 1        | Ollama (local)  | No            | Permanent free, your hardware  |
| 2        | Pollinations    | **No**        | Zero-key cloud free tier       |
| 3        | Free.ai         | **No**        | Anonymous free tokens          |
| 4        | AI Horde        | **No**        | Anonymous (inventory-ready)    |
| 5        | Groq free       | Optional      | Free tier with key             |
| 6        | OpenRouter free | Optional      | `:free` models                 |
| 7        | Together free   | Optional      | Free tier                      |

Seamless failover — work never pauses on rate limits or missing keys. `resource_inventory()` reports capacity_score, free_nokey_slots, and available providers every cycle so the system can acquire and control free resources autonomously.

## Currency fleet signal + experiment ranking

`GitHubSeamless.fetch_currency_signals()` pulls version + capabilities + **top_experiment / top_score / next_concrete_step** from `eric847b/zero-cost-wealth-playbook-tool` (CURRENCY_STATUS.md JSON).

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

v0.5.83 adds `priority_quadratic_mean` (RMS) for additional central-tendency insight on continuous_roi_rank (#58). Full version parity.

v0.5.82 adds `priority_geometric_mean` for multiplicative central-tendency insight on continuous_roi_rank (#58). Full version parity.

v0.5.81 adds `priority_harmonic_mean` for additional central-tendency insight on continuous_roi_rank (#58). Full version parity.

## Releases & Windows executable

**v0.5.93 is published.** Download from the [Releases page](https://github.com/eric847b/singularity-operator/releases/tag/v0.5.93).

Assets include:
- `singularity-operator.exe`
- `singularity-groq.exe`
- Python wheel + sdist
- `SHA256SUMS` for integrity verification

## What's New in v0.5.93
- Add `priority_quartile_ratio` (Q3 / Q1) for relative middle-spread insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator, currency_action
- Currency Path CTA live on README

## What's New in v0.5.92
- Add `priority_decile_ratio` (P90 / P10) for relative outer-spread insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator, currency_action
- Currency Path CTA live on README

## What's New in v0.5.91
- Add `priority_decile_range` (P90 − P10) for robust outer-spread insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator, currency_action
- Currency Path CTA live on README

## What's New in v0.5.90
- Add `priority_midmean` (mean of middle half, discards outer 25% each side) for robust central-tendency insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator, currency_action
- Currency Path CTA live on README

## What's New in v0.5.89
- Add `priority_trimean` ((Q1 + 2×median + Q3)/4) for robust central-tendency insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator, currency_action

## What's New in v0.5.88
- Expanded free resource acquisition: Free.ai + AI Horde no-key providers
- Live `resource_inventory()` with capacity_score and free_nokey_slots
- Orchestrator surfaces inventory every cycle for autonomous control
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator

*Status: v0.5.93 released with assets; priority_quartile_ratio + full parity; currency path CTA live; Auto-Evolve continuous.*

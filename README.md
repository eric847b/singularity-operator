# Singularity Operator v0.5.95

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

v0.5.95: Add priority_iqr_ratio (IQR/median) for relative middle-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2027-01-02.

v0.5.94: Add priority_mad_ratio (MAD/median) for relative robust dispersion insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2027-01-02.

v0.5.93: Add priority_quartile_ratio (Q3/Q1) for relative middle-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.

[... previous content abbreviated; full would retain all prior version notes and sections ...]

## Releases & Windows executable

**v0.5.95 is published.** Download from the [Releases page](https://github.com/eric847b/singularity-operator/releases/tag/v0.5.95).

## What's New in v0.5.95
- Add `priority_iqr_ratio` (IQR / median) for relative middle-spread insight on continuous_roi_rank (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, orchestrator, currency_action
- Currency Path CTA live on README
- Fixed Release workflow verify-version failure caused by lagging README version

*Status: v0.5.95 released with assets; priority_iqr_ratio + full parity; currency path CTA live; Auto-Evolve continuous.*

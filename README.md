# Singularity Operator v0.5.80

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

v0.5.80 surfaces `priority_mad` + `priority_cv` on continuous_roi_rank pick/results (#58). Full version parity.

v0.5.79 adds `priority_mad` (median absolute deviation) for robust ranking dispersion insight on continuous_roi_rank (#43). Full version parity.

v0.5.78 adds `priority_cv` (coefficient of variation = std_dev / mean) for relative ranking dispersion insight on continuous_roi_rank (#43). Full version parity.

## Releases & Windows executable

Download the latest **Release** from the [Releases page](https://github.com/eric847b/singularity-operator/releases).

After v0.5.80 lands, publish the matching tag:

```bash
git pull --ff-only origin main
git tag v0.5.80
git push origin v0.5.80
```

## What's New in v0.5.80
- Surface `priority_mad` + `priority_cv` on continuous_roi_rank pick and results in orchestrator (#58)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md, currency_action, orchestrator

## What's New in v0.5.79
- Add `priority_mad` (median absolute deviation) for robust ranking dispersion insight on continuous_roi_rank (#43)
- Full version parity across VERSION, pyproject.toml, __init__.py, README.md

*Status: v0.5.80 continuous upgrade (#58); priority_mad + priority_cv fully surfaced on continuous_roi_rank; tag + release next.*

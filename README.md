# Singularity Operator v0.5.58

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
`FreeAIClient.get_status()` surfaces live available providers + tally for ROI / Orchestrator.

## Currency fleet signal + experiment ranking

`GitHubSeamless.fetch_currency_signals()` pulls version + capabilities + **top_experiment / top_score / next_concrete_step** from `eric847b/zero-cost-wealth-playbook-tool` (CURRENCY_STATUS.md JSON).  
Orchestrator task `currency_signal` stores the signal; `continuous_roi_rank` **hard-biases** toward the highest expected $/effort open experiment when the signal is live.

v0.5.58 adds `runway_bias_factor` (urgency multiplier when runway_weeks is short) into currency action for continuous_roi_rank wealth bias.

v0.5.57 wires `runway_weeks` + `weekly_net` + `net` from the currency signal into continuous_roi_rank and currency action for wealth runway bias.

v0.5.56 adds `priority_mode_share` (mode frequency / n) for relative mode strength insight on priority scores.

v0.5.55 adds `priority_mode_frequency` (count of most frequent priority score) for mode strength insight on priority scores.

v0.5.54 adds `priority_mode` (most frequent priority score) for distribution mode insight on priority scores.

v0.5.53 adds `priority_outlier_count` for distribution anomaly insight on priority scores.

## Releases & Windows executable

Download the latest **Release** from the [Releases page](https://github.com/eric847b/singularity-operator/releases).

- **`singularity-operator.exe`** — single-file Windows launcher
- Wheel / sdist for `pip install`
- **`SHA256SUMS`** — verify downloaded release assets before use

The release workflow checks that `VERSION`, `pyproject.toml`, `singularity_operator/__init__.py`, the README heading, and the pushed tag all agree. Required builds fail closed; optional executable builds are not silently ignored.

After the v0.5.58 changes are merged, publish the matching tag:

```bash
git pull --ff-only origin main
git tag v0.5.58
git push origin v0.5.58
```

## What's New in v0.5.58
- Currency action adds `runway_bias_factor` for urgency bias when runway is short into continuous_roi_rank (#43). Version parity.

## What's New in v0.5.57
- Currency action wires `runway_weeks` + `weekly_net` + `net` into continuous_roi_rank and currency action for wealth runway bias (#43). Version parity restored.

## What's New in v0.5.56
- Currency action adds `priority_mode_share` for relative mode strength insight on priority scores (#43). Version parity restored.

## What's New in v0.5.55
- Currency action adds `priority_mode_frequency` for mode strength insight on priority scores (#43). Version parity restored.

## What's New in v0.5.54
- Currency action adds `priority_mode` for distribution mode insight on priority scores (#43). Version parity restored.

*Status: v0.5.58 version parity complete; publish tag after CI passes.*

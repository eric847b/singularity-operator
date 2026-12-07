# Continuous Free-AI Context & Roadmap

**Last updated:** 2026-12-07  
**Purpose:** Keep free AIs (local + Pollinations no-key + free tiers) fully context-aware and connected to everything they need while they add software and fix things continuously.

## Hard Constraint (2026-10-15, still active)
Private repos consume limited GitHub Actions minutes (Free plan ~2,000 Linux minutes/month). Public repos on standard runners are **unlimited and free**.

**Consequence:** Fleet Maintenance and other scheduled workflows on the private `autonomous-github-agent` stay disabled or throttled. Do not re-enable heavy private schedules until the architecture is public-first or self-hosted.

## Fleet (always in scope)
- `eric847b/AI-Collaboration-Hub` — public — FreeAIRotator + suite + CI Self-Heal (prefer for continuous work)
- `eric847b/singularity-operator` — public — FreeAIClient + Auto-Evolve — **v0.5.62** (agent.md + roadmap Phase 5)
- `eric847b/autonomous-github-agent` — **private** — control plane / Catalyst (keep light; avoid frequent schedules)
- `eric847b/collabhub-modules` — public
- `eric847b/modular-hub-modernization` — public
- `eric847b/zero-cost-wealth-playbook-tool` — public — currency path: tracker, runway, experiment rank/suggest, quote

## Free AI Pool (never pause)
1. Local first (Ollama / LM Studio / LocalAI) — permanent free
2. Pollinations no-key (`text.pollinations.ai/openai`)
3. Free tiers: Groq, OpenRouter `:free`, Together, HF, Gemini (when keys present)

## Standing Prompt Patterns

### Pure "Your choice" / "Continue"
```
Your choice. Highest-return root action first. Improve zero-cost continuous development, free AI capacity, currency/wealth path, and software that fixes itself. Keep full context of the fleet. Respect private Actions minute limit — prefer public repos and local runners. Produce real measurable progress. Follow agent.md.
```

## Current High-ROI Themes (updated 2026-12-07)
1. **Real currency delivery** — act on live top experiment from zero-cost-wealth-playbook-tool; surface concrete next human step; ledger only on real evidence.
2. **Public-first continuous loops** — keep Auto-Evolve, ROI, quality gates, free-AI refinement on public repos only.
3. **Agent coherence** — agent.md is now the canonical instruction set for every AI operator on this repo.
4. **Minimize private quota burn** — throttle CI, prefer workflow_dispatch on private repos.
5. Expand free AI capacity and reliability (FreeAIClient.get_status live; tests + .bandit keep quality clean).

## Recent measurable progress
- singularity-operator **v0.5.62**: agent.md created; ROADMAP Phase 5 (Agent & Fleet Coherence); CONTINUOUS_CONTEXT refreshed.
- singularity-operator **v0.5.61**: priority_above_mean_count + full version parity.
- singularity-operator **v0.5.60**: continuous_roi_rank surfaces effective_priority_score / runway_bias_factor.
- Continuous Auto-Evolve success streak on public runners.

## Recommended Architecture Adjustments
- Keep singularity-operator + AI-Collaboration-Hub as the primary never-pausing engines.
- Prefer `workflow_dispatch` over frequent cron on private repos.
- Next: execute or surface the top currency experiment concrete step; resolve any remaining dirty Dependabot PRs only when clean/green.

## How free AIs stay connected
- Shared free provider pool across the core repos
- agent.md + this file + ROADMAP.md + evolution reports give persistent context
- Failover so work never stops on rate limits or missing keys

When prompted with "your choice" or "continue", prioritize the highest-return root action that compounds continuous development **and currency path** without burning private Actions minutes. Always follow agent.md.

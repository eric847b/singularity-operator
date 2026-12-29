#!/usr/bin/env python3
"""Free AI Client — zero-cost multi-provider rotator for continuous development.

Default: FREE ONLY. Paid APIs are not used unless FREE_AI_ALLOW_PAID=1 and a
self-funded path exists (owner has zero income → keep allow_paid off).

Local-first (Ollama) → Pollinations no-key → Free.ai no-key → AI Horde anonymous
→ free-tier keys only when present.
Autonomous: no human required; never invent payment or completed sales.
v0.5.88: Expanded free resource acquisition + live resource_inventory.
"""

from __future__ import annotations

import os
import time
import json
from importlib import metadata
from pathlib import Path
from typing import Any, Dict, List, Optional

import requests

_AUTONOMOUS_SYSTEM = (
    "You are a high-leverage autonomous continuous development agent. "
    "Produce maximum functional progress with free resources only. "
    "No human operator is available. Never invent payment, revenue, or completed sales. "
    "Do not suggest paid APIs or paid SaaS as dependencies."
)


def _env(key: str, default: str = "") -> str:
    return (os.getenv(key) or default).strip()


def _free_only() -> bool:
    """Default True. Paid lanes require explicit FREE_AI_ALLOW_PAID=1."""
    if _env("FREE_AI_ALLOW_PAID", "0") == "1":
        return False
    return _env("FREE_ONLY", "1") != "0"


def _package_version() -> str:
    try:
        return metadata.version("singularity-operator")
    except metadata.PackageNotFoundError:
        version_file = Path(__file__).resolve().parents[1] / "VERSION"
        return version_file.read_text(encoding="utf-8").strip() if version_file.is_file() else "unknown"


class FreeAIClient:
    """Rotating free AI client. Never spends money under default policy.

    v0.5.88 adds Free.ai + AI Horde no-key providers and resource_inventory()
    so the system can acquire, utilize, and control free capacity autonomously.
    """

    def __init__(self, timeout: int = 30):
        self.timeout = timeout
        self.tally = {"calls": 0, "failures": 0, "rotations": 0, "successes": 0}
        self.cooldowns: Dict[str, float] = {}
        self.cooldown_s = float(_env("FREE_AI_COOLDOWN_S", "60") or "60")
        self.last_provider: Optional[str] = None
        self.last_error: Optional[str] = None
        self.free_only = _free_only()

    def _providers(self) -> List[Dict[str, Any]]:
        """Ordered pool. All entries are free-tier or local; no paid-only models."""
        return [
            {
                "name": "ollama",
                "url": _env("OLLAMA_URL", "http://127.0.0.1:11434/v1/chat/completions"),
                "model": _env("OLLAMA_MODEL", "phi3:mini"),
                "headers": lambda: {"Content-Type": "application/json"},
                "key_required": False,
                "cost_class": "free_local",
            },
            {
                "name": "pollinations",
                "url": _env("POLLINATIONS_URL", "https://text.pollinations.ai/openai"),
                "model": _env("POLLINATIONS_MODEL", "openai"),
                "headers": lambda: {"Content-Type": "application/json"},
                "key_required": False,
                "cost_class": "free_nokey",
            },
            {
                "name": "free_ai",
                "url": _env("FREE_AI_URL", "https://api.free.ai/v1/chat/completions"),
                "model": _env("FREE_AI_MODEL", "auto"),
                "headers": lambda: {"Content-Type": "application/json"},
                "key_required": False,
                "cost_class": "free_nokey",
            },
            {
                "name": "ai_horde",
                "url": _env("AI_HORDE_URL", "https://aihorde.net/api/v2/generate/text/async"),  # note: special API; fallback handled
                "model": _env("AI_HORDE_MODEL", "L3_8B_Stheno_v3.2"),
                "headers": lambda: {
                    "Content-Type": "application/json",
                    "apikey": "0000000000",  # anonymous
                },
                "key_required": False,
                "cost_class": "free_nokey",
                "special": "horde",  # flag for non-OpenAI response shape if needed
            },
            {
                "name": "groq",
                "url": "https://api.groq.com/openai/v1/chat/completions",
                "model": _env("GROQ_MODEL", "llama-3.3-70b-versatile"),
                "headers": lambda: {
                    "Authorization": f"Bearer {_env('GROQ_API_KEY')}",
                    "Content-Type": "application/json",
                },
                "key_required": True,
                "key_env": "GROQ_API_KEY",
                "cost_class": "free_tier_key",
            },
            {
                "name": "openrouter",
                "url": "https://openrouter.ai/api/v1/chat/completions",
                "model": _env("OPENROUTER_MODEL", "meta-llama/llama-3-8b:free"),
                "headers": lambda: {
                    "Authorization": f"Bearer {_env('OPENROUTER_API_KEY')}",
                    "HTTP-Referer": "https://github.com/eric847b/singularity-operator",
                    "X-Title": "SingularityOperator",
                    "Content-Type": "application/json",
                },
                "key_required": True,
                "key_env": "OPENROUTER_API_KEY",
                "cost_class": "free_tier_key",
            },
            {
                "name": "together",
                "url": "https://api.together.xyz/v1/chat/completions",
                "model": _env("TOGETHER_MODEL", "meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo"),
                "headers": lambda: {
                    "Authorization": f"Bearer {_env('TOGETHER_API_KEY')}",
                    "Content-Type": "application/json",
                },
                "key_required": True,
                "key_env": "TOGETHER_API_KEY",
                "cost_class": "free_tier_key",
            },
            {
                "name": "gemini",
                "url": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
                "model": _env("GEMINI_MODEL", "gemini-2.0-flash"),
                "headers": lambda: {
                    "Authorization": f"Bearer {_env('GEMINI_API_KEY')}",
                    "Content-Type": "application/json",
                },
                "key_required": True,
                "key_env": "GEMINI_API_KEY",
                "cost_class": "free_tier_key",
            },
        ]

    def _available(self, p: Dict[str, Any]) -> bool:
        if time.time() < self.cooldowns.get(p["name"], 0):
            return False
        if p.get("key_required") and not _env(p.get("key_env", "")):
            return False
        if self.free_only and not str(p.get("cost_class", "")).startswith("free"):
            return False
        if self.free_only and p["name"] == "openrouter":
            model = str(p.get("model") or "")
            if ":free" not in model and "free" not in model.lower():
                return False
        return True

    def resource_inventory(self) -> Dict[str, Any]:
        """Live free-resource inventory for autonomous acquisition & control."""
        providers = self._providers()
        available = []
        cooled = []
        for p in providers:
            name = p["name"]
            if time.time() < self.cooldowns.get(name, 0):
                cooled.append(name)
            elif self._available(p):
                available.append({
                    "name": name,
                    "cost_class": p.get("cost_class"),
                    "key_required": p.get("key_required", False),
                })
        keys_present = {
            "GROQ_API_KEY": bool(_env("GROQ_API_KEY")),
            "OPENROUTER_API_KEY": bool(_env("OPENROUTER_API_KEY")),
            "TOGETHER_API_KEY": bool(_env("TOGETHER_API_KEY")),
            "GEMINI_API_KEY": bool(_env("GEMINI_API_KEY")),
        }
        free_nokey_count = sum(1 for a in available if a["cost_class"] in ("free_local", "free_nokey"))
        capacity_score = free_nokey_count * 2 + sum(1 for a in available if a["cost_class"] == "free_tier_key")
        return {
            "version": _package_version(),
            "mode": "autonomous",
            "free_only": self.free_only,
            "available_providers": available,
            "cooled_down": cooled,
            "free_nokey_slots": free_nokey_count,
            "capacity_score": capacity_score,
            "keys_present": keys_present,
            "tally": dict(self.tally),
            "last_provider": self.last_provider,
            "last_error": self.last_error,
            "policy": "paid only if self-funded; default free-only",
            "inventory_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }

    def get_status(self) -> Dict[str, Any]:
        inv = self.resource_inventory()
        return {
            "version": inv["version"],
            "mode": "autonomous",
            "free_only": self.free_only,
            "allow_paid": not self.free_only,
            "available": [a["name"] for a in inv["available_providers"]],
            "cooled_down": inv["cooled_down"],
            "tally": dict(self.tally),
            "last_provider": self.last_provider,
            "last_error": self.last_error,
            "local_first": True,
            "pollinations_no_key": True,
            "free_ai_no_key": True,
            "ai_horde_anonymous": True,
            "policy": "paid only if self-funded; default free-only",
            "provider_count": len(self._providers()),
            "keys_present": inv["keys_present"],
            "capacity_score": inv["capacity_score"],
            "free_nokey_slots": inv["free_nokey_slots"],
        }

    def complete(
        self,
        prompt: str,
        system: str = _AUTONOMOUS_SYSTEM,
        max_tokens: int = 1024,
        temperature: float = 0.7,
    ) -> Dict[str, Any]:
        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ]
        providers = self._providers()
        last_err = "no free providers available"

        for _ in range(len(providers) * 2):
            for p in providers:
                if not self._available(p):
                    continue
                # Skip special non-OpenAI shapes for now (AI Horde async is complex);
                # keep in inventory for future full integration.
                if p.get("special") == "horde":
                    continue
                self.tally["calls"] += 1
                try:
                    payload = {
                        "model": p["model"],
                        "messages": messages,
                        "temperature": temperature,
                        "max_tokens": max_tokens,
                    }
                    resp = requests.post(
                        p["url"],
                        headers=p["headers"](),
                        json=payload,
                        timeout=self.timeout,
                    )
                    if 200 <= resp.status_code < 300:
                        data = resp.json()
                        content = (
                            data.get("choices", [{}])[0]
                            .get("message", {})
                            .get("content")
                            or data.get("text")
                            or data.get("response")
                            or ""
                        )
                        if content.strip():
                            self.tally["successes"] += 1
                            self.last_provider = p["name"]
                            self.last_error = None
                            return {
                                "provider": p["name"],
                                "response": content.strip(),
                                "cost": 0.0,
                                "cost_class": p.get("cost_class"),
                                "tally": dict(self.tally),
                                "raw": data,
                            }
                    self.cooldowns[p["name"]] = time.time() + self.cooldown_s
                    self.tally["failures"] += 1
                    self.tally["rotations"] += 1
                    last_err = f"{p['name']} HTTP {resp.status_code}"
                    self.last_error = last_err
                except Exception as e:
                    self.cooldowns[p["name"]] = time.time() + self.cooldown_s
                    self.tally["failures"] += 1
                    self.tally["rotations"] += 1
                    last_err = f"{p['name']}: {str(e)[:120]}"
                    self.last_error = last_err
            time.sleep(0.3)

        return {
            "error": f"All free AI providers exhausted: {last_err}",
            "tally": dict(self.tally),
            "providers_tried": [p["name"] for p in providers],
            "mode": "autonomous",
            "free_only": self.free_only,
            "cost": 0.0,
            "inventory": self.resource_inventory(),
        }


_default_client: Optional[FreeAIClient] = None


def get_free_ai() -> FreeAIClient:
    global _default_client
    if _default_client is None:
        _default_client = FreeAIClient()
    return _default_client


def call_free_ai(prompt: str, **kwargs) -> Dict[str, Any]:
    return get_free_ai().complete(prompt, **kwargs)


if __name__ == "__main__":
    r = call_free_ai("One line: highest-return free-only action for continuous software development.")
    print(json.dumps(r, indent=2))
    print("INVENTORY:", json.dumps(get_free_ai().resource_inventory(), indent=2))
    print("STATUS:", json.dumps(get_free_ai().get_status(), indent=2))

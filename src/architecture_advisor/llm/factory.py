from __future__ import annotations

import os

from .base import EchoClient, LLMClient


def get_client(provider: str | None = None) -> LLMClient:
    """Return the LLM client named by LLM_PROVIDER (default: offline echo stub)."""
    name = (provider or os.environ.get("LLM_PROVIDER", "echo")).lower()
    if name == "echo":
        return EchoClient()
    # Add the adapter for the chosen AI service here (see README, "Configuration").
    raise ValueError(f"LLM provider '{name}' is not set up. Only 'echo' is available until an AI service adapter is added.")

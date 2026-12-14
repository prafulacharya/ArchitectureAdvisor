from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol


@dataclass(frozen=True)
class Message:
    role: Literal["system", "user", "assistant"]
    content: str


class LLMClient(Protocol):
    """What every AI-service adapter must provide."""

    def complete(self, messages: list[Message]) -> str: ...


class EchoClient:
    """Offline stub used until a real AI service adapter is added. Never calls the network."""

    def complete(self, messages: list[Message]) -> str:
        last = next((m.content for m in reversed(messages) if m.role == "user"), "")
        return f"[echo] {last}"

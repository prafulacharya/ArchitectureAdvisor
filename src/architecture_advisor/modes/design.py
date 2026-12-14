"""Mode 1: Design (new projects). Interview -> Recommend -> Deliver."""

from __future__ import annotations

from dataclasses import dataclass, field

from ..llm import LLMClient, Message

INTERVIEW_TOPICS = [
    "requirements",
    "expected load",
    "data volume",
    "latency",
    "budget",
    "client's cloud",
    "team skills",
    "compliance needs",
]


@dataclass
class DesignSession:
    llm: LLMClient
    answers: dict[str, str] = field(default_factory=dict)

    def next_question(self) -> str | None:
        for topic in INTERVIEW_TOPICS:
            if topic not in self.answers:
                return f"Tell me about the {topic}."
        return None

    def answer(self, topic: str, text: str) -> None:
        self.answers[topic] = text

    def recommend(self) -> str:
        # TODO(agent engineer): ground on knowledge/ reference architectures; return 2-3 options with trade-offs.
        summary = "\n".join(f"- {k}: {v}" for k, v in self.answers.items())
        return self.llm.complete([
            Message("system", "You are Embitel's Architecture Advisor. Propose 2-3 options and recommend one."),
            Message("user", summary),
        ])

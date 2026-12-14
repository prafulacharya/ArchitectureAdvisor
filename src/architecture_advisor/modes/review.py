"""Mode 2: Review & Scale (existing projects). Describe -> Assess -> Deliver."""

from __future__ import annotations

from dataclasses import dataclass

from ..llm import LLMClient, Message

CHECKLIST_AREAS = [
    "scalability",
    "reliability",
    "cost",
    "security",
    "observability",
    "maintainability",
]


@dataclass
class ReviewSession:
    llm: LLMClient

    def assess(self, description: str) -> str:
        # TODO(agent engineer): load knowledge/review-checklists and score each area.
        return self.llm.complete([
            Message("system", "Assess this system against: " + ", ".join(CHECKLIST_AREAS) + ". Quick wins first."),
            Message("user", description),
        ])

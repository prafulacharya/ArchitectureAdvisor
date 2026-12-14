"""Input guardrail: v1 accepts general descriptions only, never client material."""

from __future__ import annotations

import re

WARNING = (
    "Please describe the system in general terms only. Do not paste client code, "
    "configs, diagrams or data."
)

# Simple signals that the input looks like pasted code or config rather than a description.
_SUSPECT_PATTERNS = [
    r"```",
    r"^\s*(def|class|import|from|package|public|private)\s",
    r"^\s*resource\s+\"",          # Terraform
    r"^\s*apiVersion:\s",           # Kubernetes YAML
    r"(?i)(api[_-]?key|secret|password|token)\s*[:=]",
    r"-----BEGIN [A-Z ]+-----",
]


def looks_like_client_material(text: str) -> bool:
    return any(re.search(p, text, flags=re.MULTILINE) for p in _SUSPECT_PATTERNS)

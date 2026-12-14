"""Provider-agnostic LLM interface.

All agent logic talks to `LLMClient`
only, so the AI service can be swapped without touching the modes.
"""

from .base import LLMClient, Message
from .factory import get_client

__all__ = ["LLMClient", "Message", "get_client"]

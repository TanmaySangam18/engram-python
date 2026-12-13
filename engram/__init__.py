"""
ENGRAM — The first AI memory system with a formal proof against capability elevation.
"""

from .client import Engram, AsyncEngram
from .exceptions import EngramError, AuthError, RateLimitError

__version__ = "0.1.0"
__all__ = ["Engram", "AsyncEngram", "EngramError", "AuthError", "RateLimitError"]

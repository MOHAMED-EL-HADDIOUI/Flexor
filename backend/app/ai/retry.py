"""Retry Logic — Exponential backoff and retry strategies."""
import asyncio
import random
from typing import Callable, Any
import logging

logger = logging.getLogger(__name__)


async def retry_with_backoff(func: Callable, max_retries: int = 3, base_delay: float = 1.0, max_delay: float = 60.0, exponential: bool = True) -> Any:
    last_exception = None
    for attempt in range(max_retries + 1):
        try:
            return await func()
        except Exception as e:
            last_exception = e
            if attempt == max_retries:
                break
            delay = base_delay * (2 ** attempt) if exponential else base_delay
            delay = min(delay, max_delay)
            delay += random.uniform(0, delay * 0.1)
            logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay:.1f}s")
            await asyncio.sleep(delay)

    raise last_exception


class RetryConfig:
    def __init__(self, max_retries: int = 3, base_delay: float = 1.0, max_delay: float = 60.0, exponential: bool = True):
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.exponential = exponential


DEFAULT_CONFIG = RetryConfig()

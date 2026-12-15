from __future__ import annotations

import logging

from ..config import Settings
from .base import GenerationContext, LLMClient, LLMError
from .mock import MockLLM
from .openai_compat import OpenAICompatLLM

logger = logging.getLogger(__name__)

__all__ = [
    "GenerationContext",
    "LLMClient",
    "LLMError",
    "MockLLM",
    "OpenAICompatLLM",
    "build_llm",
]


def build_llm(settings: Settings) -> LLMClient:
    provider = settings.llm_provider
    if provider == "mock":
        logger.info("LLM: офлайн-режим (mock)")
        return MockLLM()
    if provider in {"openai", "openrouter", "ollama", "lmstudio"}:
        if not settings.llm_api_key and provider in {"openai", "openrouter"}:
            logger.warning("LLM_PROVIDER=%s, но LLM_API_KEY не задан — использую mock", provider)
            return MockLLM()
        logger.info("LLM: %s (%s, модель %s)", provider, settings.llm_base_url, settings.llm_model)
        return OpenAICompatLLM(
            base_url=settings.llm_base_url,
            api_key=settings.llm_api_key,
            model=settings.llm_model,
            temperature=settings.llm_temperature,
            max_tokens=settings.llm_max_tokens,
        )
    logger.warning("Неизвестный LLM_PROVIDER=%r — использую mock", provider)
    return MockLLM()

"""LLM-клиент для любого OpenAI-совместимого API (OpenAI, OpenRouter, Ollama, LM Studio…)."""

from __future__ import annotations

import asyncio

import httpx

from .base import GenerationContext, LLMClient, LLMError


class OpenAICompatLLM(LLMClient):
    name = "openai"

    def __init__(
        self,
        *,
        base_url: str,
        api_key: str,
        model: str,
        temperature: float = 0.85,
        max_tokens: int = 300,
        timeout: float = 60.0,
        retries: int = 1,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout = timeout
        self.retries = retries
        self._client: httpx.AsyncClient | None = None

    def _get_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            headers = {"Content-Type": "application/json"}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            self._client = httpx.AsyncClient(timeout=self.timeout, headers=headers)
        return self._client

    async def aclose(self) -> None:
        if self._client is not None and not self._client.is_closed:
            await self._client.aclose()

    async def complete(
        self,
        messages: list[dict[str, str]],
        *,
        context: GenerationContext | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature if temperature is None else temperature,
            "max_tokens": self.max_tokens if max_tokens is None else max_tokens,
        }
        url = f"{self.base_url}/chat/completions"
        last_error: Exception | None = None
        for attempt in range(self.retries + 1):
            try:
                response = await self._get_client().post(url, json=payload)
                if response.status_code >= 400:
                    body = response.text[:300]
                    raise LLMError(f"LLM вернул {response.status_code}: {body}")
                data = response.json()
                choices = data.get("choices") or []
                if not choices:
                    raise LLMError("LLM вернул пустой список choices")
                message = choices[0].get("message") or {}
                content = (message.get("content") or "").strip()
                if not content:
                    raise LLMError("LLM вернул пустой ответ")
                return content
            except (httpx.HTTPError, ValueError, KeyError, LLMError) as exc:
                last_error = exc
                if attempt < self.retries:
                    await asyncio.sleep(0.5 * (attempt + 1))
        raise LLMError(str(last_error) if last_error else "неизвестная ошибка LLM")

import os
import time
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

from backend.llm.gemini import GeminiClient
from backend.llm.groq_client import GroqClient
from backend.llm.openai_client import OpenAIClient

load_dotenv()
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


class LLMRouter:

    def __init__(self):
        self.openai = OpenAIClient()
        self.gemini = GeminiClient()
        self.groq = GroqClient()
        self.default_provider = os.getenv("LLM_DEFAULT_PROVIDER", "openai").lower()
        self.fallback_provider = os.getenv("LLM_FALLBACK_PROVIDER", "groq").lower()
        self.fallback_enabled = os.getenv("LLM_FALLBACK_ENABLED", "true").lower() == "true"

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        provider: Optional[str] = None,
        temperature: float = 0.2,
        max_tokens: int = 1024,
    ):

        provider = (provider or self.default_provider).lower()
        providers = [provider]
        if self.fallback_enabled and self.fallback_provider and self.fallback_provider != provider:
            providers.append(self.fallback_provider)

        last_error = None
        for current in providers:
            started = time.monotonic()
            try:
                client = {"openai": self.openai, "gemini": self.gemini, "groq": self.groq}.get(current)
                if client is None:
                    raise ValueError(f"Unsupported provider: {current}")
                response = client.generate(
                    prompt=prompt,
                    system_prompt=system_prompt,
                    temperature=temperature,
                    max_tokens=max_tokens,
                )
                response["provider"] = current
                response.setdefault("latency_ms", round((time.monotonic() - started) * 1000, 2))
                return response
            except Exception as exc:
                last_error = exc
        raise RuntimeError(f"All configured LLM providers failed: {last_error}")

    def health(self, provider: Optional[str] = None):
        if provider:
            client = {"openai": self.openai, "gemini": self.gemini, "groq": self.groq}.get(provider.lower())
            return bool(client and getattr(client, "health", lambda: True)())
        return {
            "openai": self.openai.api_key is not None and bool(self.openai.model),
            "gemini": self.gemini.api_key is not None and bool(self.gemini.model),
            "groq": bool(getattr(self.groq, "api_key", None)),
        }


if __name__ == "__main__":

    router = LLMRouter()

    print(router.health())

    response = router.generate(
        prompt="Explain Machine Learning in simple words."
    )

    print(response["content"])

    print(response["usage"])
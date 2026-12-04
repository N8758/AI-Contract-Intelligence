import os
import time
from pathlib import Path
from typing import Optional

import requests
from dotenv import load_dotenv

load_dotenv()
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


class GeminiClient:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model = os.getenv("GEMINI_MODEL")
        self.timeout = float(os.getenv("LLM_TIMEOUT", "120"))

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.2,
        max_tokens: int = 1024,
    ):
        if not self.api_key or not self.model:
            raise RuntimeError("Gemini is not configured")

        text = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        started = time.monotonic()
        response = requests.post(
            url,
            params={"key": self.api_key},
            json={
                "contents": [{"parts": [{"text": text}]}],
                "generationConfig": {
                    "temperature": temperature,
                    "maxOutputTokens": max_tokens,
                },
            },
            timeout=self.timeout,
        )
        response.raise_for_status()
        data = response.json()
        content = "".join(
            part.get("text", "")
            for candidate in data.get("candidates", [])
            for part in candidate.get("content", {}).get("parts", [])
        )
        usage = data.get("usageMetadata", {})
        prompt_tokens = usage.get("promptTokenCount", 0)
        completion_tokens = usage.get("candidatesTokenCount", 0)
        return {
            "success": True,
            "content": content,
            "model": self.model,
            "usage": {
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "total_tokens": usage.get("totalTokenCount", prompt_tokens + completion_tokens),
            },
            "finish_reason": data.get("candidates", [{}])[0].get("finishReason", "STOP"),
            "latency_ms": round((time.monotonic() - started) * 1000, 2),
        }
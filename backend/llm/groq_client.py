import os
import time
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from groq import Groq

load_dotenv()
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


class GroqClient:

    def __init__(self):

        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

        self.timeout = float(os.getenv("LLM_TIMEOUT", "120"))
        self.client = Groq(api_key=self.api_key, timeout=self.timeout) if self.api_key else None

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.2,
        max_tokens: int = 1024,
    ):
        if not self.client:
            raise RuntimeError("Groq is not configured")

        messages = []

        if system_prompt:
            messages.append(
                {
                    "role": "system",
                    "content": system_prompt,
                }
            )

        messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        started = time.monotonic()
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_completion_tokens=max_tokens,
        )

        return {
            "success": True,
            "content": response.choices[0].message.content,
            "model": self.model,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            },
            "finish_reason": response.choices[0].finish_reason,
            "latency_ms": round((time.monotonic() - started) * 1000, 2),
        }

    def health(self):

        try:

            self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": "Hello",
                    }
                ],
                max_completion_tokens=5,
            )

            return True

        except Exception as e:

            print(e)

            return False


if __name__ == "__main__":

    client = GroqClient()

    print(client.health())

    response = client.generate(
        "Explain AI in one sentence."
    )

    print(response["content"])

    print(response["usage"])
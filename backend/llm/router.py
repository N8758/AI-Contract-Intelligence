from typing import Optional

from backend.llm.groq_client import GroqClient


class LLMRouter:

    def __init__(self):

        self.groq = GroqClient()

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        provider: str = "groq",
        temperature: float = 0.2,
        max_tokens: int = 1024,
    ):

        provider = provider.lower()

        if provider == "groq":

            return self.groq.generate(
                prompt=prompt,
                system_prompt=system_prompt,
                temperature=temperature,
                max_tokens=max_tokens,
            )

        raise ValueError(f"Unsupported provider : {provider}")

    def health(self):

        return {
            "groq": self.groq.health()
        }


if __name__ == "__main__":

    router = LLMRouter()

    print(router.health())

    response = router.generate(
        prompt="Explain Machine Learning in simple words."
    )

    print(response["content"])

    print(response["usage"])
import math


class TokenCounter:

    def estimate_tokens(self, text: str) -> int:

        if not text:
            return 0

        return math.ceil(len(text.split()) * 1.3)

    def count_prompt_tokens(self, prompt: str) -> int:

        return self.estimate_tokens(prompt)

    def count_completion_tokens(self, completion: str) -> int:

        return self.estimate_tokens(completion)

    def count_total_tokens(
        self,
        prompt: str,
        completion: str,
    ):

        prompt_tokens = self.count_prompt_tokens(prompt)

        completion_tokens = self.count_completion_tokens(completion)

        total_tokens = prompt_tokens + completion_tokens

        return {

            "prompt_tokens": prompt_tokens,

            "completion_tokens": completion_tokens,

            "total_tokens": total_tokens

        }

    def estimate_cost(
        self,
        prompt_tokens: int,
        completion_tokens: int,
        input_price_per_million: float = 0.05,
        output_price_per_million: float = 0.08,
    ):

        input_cost = (
            prompt_tokens / 1_000_000
        ) * input_price_per_million

        output_cost = (
            completion_tokens / 1_000_000
        ) * output_price_per_million

        total_cost = input_cost + output_cost

        return {

            "input_cost": round(input_cost, 8),

            "output_cost": round(output_cost, 8),

            "total_cost": round(total_cost, 8)

        }


if __name__ == "__main__":

    counter = TokenCounter()

    prompt = "Explain Artificial Intelligence."

    completion = (
        "Artificial Intelligence is the ability of a computer "
        "to perform tasks that normally require human intelligence."
    )

    usage = counter.count_total_tokens(
        prompt,
        completion,
    )

    cost = counter.estimate_cost(
        usage["prompt_tokens"],
        usage["completion_tokens"],
    )

    print(usage)

    print(cost)
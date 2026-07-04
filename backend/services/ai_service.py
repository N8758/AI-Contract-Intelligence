from typing import Dict, Optional

from backend.llm.router import LLMRouter
from backend.llm.token_counter import TokenCounter


class AIService:

    def __init__(self):

        self.llm = LLMRouter()

        self.token_counter = TokenCounter()

    def generate(

        self,

        prompt: str,

        provider: str = "groq",

        system_prompt: Optional[str] = None,

        temperature: float = 0.2,

        max_tokens: int = 1024,

    ) -> Dict:

        response = self.llm.generate(

            prompt=prompt,

            provider=provider,

            system_prompt=system_prompt,

            temperature=temperature,

            max_tokens=max_tokens,

        )

        return response

    def count_tokens(

        self,

        prompt: str,

        response: str,

    ):

        return self.token_counter.count_total_tokens(

            prompt,

            response,

        )
    def summarize_contract(

        self,

        contract_text: str,

    ) -> Dict:

        prompt = f"""
Summarize the following contract.

Contract:

{contract_text}

Return:

1. Executive Summary

2. Contract Type

3. Vendor

4. Important Clauses

5. Risk Level
"""

        return self.generate(

            prompt=prompt,

            provider="groq",

            temperature=0.2,

        )


    def review_contract(

        self,

        contract_text: str,

    ) -> Dict:

        prompt = f"""
Review the following contract.

Identify:

1. High Risk Clauses

2. Medium Risk Clauses

3. Missing Clauses

4. Compliance Issues

5. Final Recommendation

Contract:

{contract_text}
"""

        return self.generate(

            prompt=prompt,

            provider="groq",

            temperature=0.1,

        )


    def classify_contract(

        self,

        contract_text: str,

    ) -> Dict:

        prompt = f"""
Classify this contract.

Possible Types:

- NDA
- Employment
- Vendor
- Service Agreement
- Lease
- Purchase
- Licensing
- Other

Contract:

{contract_text}

Return only the contract type.
"""

        return self.generate(

            prompt=prompt,

            provider="groq",

            temperature=0,

        )


    def extract_risks(

        self,

        contract_text: str,

    ) -> Dict:

        prompt = f"""
Extract all risks from the following contract.

Return:

- Risk
- Severity
- Recommendation

Contract:

{contract_text}
"""

        return self.generate(

            prompt=prompt,

            provider="groq",

            temperature=0.2,

        )


    def health(

        self,

    ) -> bool:

        return self.llm.health(
            provider="groq"
        )
    def close(

        self,

    ):

        pass


if __name__ == "__main__":

    service = AIService()

    print("=" * 60)

    print("AI SERVICE TEST")

    print("=" * 60)

    print()

    print("Checking AI Health...")

    print(

        service.health()

    )

    print()

    sample_contract = """
Service Agreement

Vendor:
ABC Technologies Pvt Ltd

Client:
XYZ Corporation

The Vendor agrees to provide software development services
for twelve months.

Payment shall be made within 30 days.

Either party may terminate the agreement by providing
30 days written notice.

Confidentiality shall survive termination.
"""

    print("=" * 60)

    print("SUMMARY")

    print("=" * 60)

    summary = service.summarize_contract(

        sample_contract,

    )

    print(

        summary["content"]

    )

    print()

    print("=" * 60)

    print("CLASSIFICATION")

    print("=" * 60)

    contract_type = service.classify_contract(

        sample_contract,

    )

    print(

        contract_type["content"]

    )

    print()

    print("=" * 60)

    print("RISK ANALYSIS")

    print("=" * 60)

    risks = service.extract_risks(

        sample_contract,

    )

    print(

        risks["content"]

    )

    print()

    print("=" * 60)

    print("FULL REVIEW")

    print("=" * 60)

    review = service.review_contract(

        sample_contract,

    )

    print(

        review["content"]

    )

    service.close()
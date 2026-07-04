from datetime import datetime
import re

from backend.database.session import SessionLocal

from backend.llm.router import LLMRouter
from backend.llm.token_counter import TokenCounter

from backend.models.audit import Audit
from backend.models.trace import AgentTrace


class VerifierAgent:

    def __init__(self):

        self.db = SessionLocal()

        self.llm = LLMRouter()

        self.token_counter = TokenCounter()

        self.agent_name = "Verifier Agent"

        self.agent_role = "AI Reviewer"

    def build_prompt(

        self,

        contract,

        worker_result

    ):

        return f"""
You are an Enterprise AI Contract Reviewer.

Read the ORIGINAL DOCUMENT carefully.

Original Document:

{contract.summary}

Worker Analysis:

{worker_result["analysis"]}

Your job is:

1. Decide whether this document is actually a legal contract.

2. If it is a Resume, CV, Invoice, Research Paper, Book, Notes, Certificate or any non-contract document:

Return:

Document Type: Resume (or actual type)

Final Decision:
REJECT

Reason:
This document is not a legal contract.

3. If it is a legal contract:

Check whether it contains:

- Parties
- Scope of Work
- Payment Terms
- Confidentiality
- Intellectual Property
- Termination
- Governing Law
- Dispute Resolution
- Signatures

4. If most clauses exist:

Final Decision:
APPROVE

5. Otherwise:

Final Decision:
REJECT

Return ONLY:

Document Type
Executive Summary
Missing Clauses
Risk Level
Confidence Score
Final Decision
Reason
"""

    def create_trace(

        self,

        contract,

        usage

    ):

        trace = AgentTrace(

            contract_id=contract.id,

            trace_id=f"VERIFY-{datetime.utcnow().timestamp()}",

            agent_name=self.agent_name,

            agent_role=self.agent_role,

            model_name="groq",

            prompt_version="v1",

            step_number=3,

            input_tokens=usage["prompt_tokens"],

            output_tokens=usage["completion_tokens"],

            total_tokens=usage["total_tokens"],

            status="SUCCESS"

        )

        self.db.add(trace)

        self.db.commit()

        self.db.refresh(trace)

        return trace

    def create_audit(

        self,

        contract,

        action,

        details

    ):

        audit = Audit(

            contract_id=contract.id,

            agent_name=self.agent_name,

            agent_role=self.agent_role,

            action=action,

            status="SUCCESS",

            details=details

        )

        self.db.add(audit)

        self.db.commit()

        self.db.refresh(audit)

        return audit
    
    def verify(

        self,

        contract,

        worker_result

    ):

        try:

            prompt = self.build_prompt(

                contract,

                worker_result

            )

            response = self.llm.generate(

                prompt=prompt,

                provider="groq",

                temperature=0.1,

                max_tokens=1200,

            )

            usage = response["usage"]

            self.create_trace(

                contract,

                usage,

            )

            self.create_audit(

                contract,

                "Verifier Review",

                "Worker output verified."

            )

            contract = self.db.merge(contract)

            contract.verifier_output = response["content"]

            contract.review_status = "VERIFIED"

            contract.updated_at = datetime.utcnow()

            self.db.commit()

            decision = "REJECT"

            match = re.search(
    r"Final Decision.*?(APPROVE|REJECT)",
    response["content"],
    re.IGNORECASE | re.DOTALL,
)


            if match:
                    decision = match.group(1).upper()


            return {

                "success": True,

                "decision": decision,

                "verification": response["content"],

                "contract": contract,

                "usage": usage,

                "model": response["model"],

                "finish_reason": response["finish_reason"]

            }

        except Exception as e:

            self.db.rollback()

            return {

                "success": False,

                "error": str(e)

            }
    def close(self):

        self.db.close()


if __name__ == "__main__":

    from backend.models.contract import Contract

    db = SessionLocal()

    contract = db.query(Contract).first()

    if contract is None:

        print("No contract found in database.")

    else:

        worker_result = {

            "analysis": """
Executive Summary:
This is a sample worker output generated for testing.

Contract Type:
Service Agreement

Vendor Name:
ABC Technologies

Risk Level:
Low

Important Clauses:
Payment
Termination
Confidentiality

Confidence Score:
96%
"""
        }

        verifier = VerifierAgent()

        result = verifier.verify(

            contract,

            worker_result,

        )

        print("=" * 60)

        print("VERIFIER AGENT RESULT")

        print("=" * 60)

        print(result)

        verifier.close()

    db.close()
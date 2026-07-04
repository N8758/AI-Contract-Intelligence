from datetime import datetime

from backend.llm.router import LLMRouter
from backend.llm.token_counter import TokenCounter

from backend.database.session import SessionLocal

from backend.models.audit import Audit
from backend.models.trace import AgentTrace
import re

class WorkerAgent:

    def __init__(self):

        self.db = SessionLocal()

        self.llm = LLMRouter()

        self.token_counter = TokenCounter()

        self.agent_name = "Worker Agent"

        self.agent_role = "AI Generator"

    def build_prompt(self, contract):

        return f"""
You are an Enterprise AI Contract Analyst.

Analyze the following contract.

Contract Title:
{contract.contract_title}

Vendor:
{contract.vendor_name}

Contract Text:
{contract.summary}

Return ONLY the following:

1. Executive Summary

2. Contract Type

3. Vendor Name

4. Risk Level

5. Important Clauses

6. Missing Information

7. Recommended Action

8. Confidence Score
"""

    def create_trace(

        self,

        contract,

        usage

    ):

        trace = AgentTrace(

            contract_id=contract.id,

            trace_id=f"TRACE-{datetime.utcnow().timestamp()}",

            agent_name=self.agent_name,

            agent_role=self.agent_role,

            model_name="groq",

            prompt_version="v1",

            step_number=2,

            input_tokens=usage["prompt_tokens"],

            output_tokens=usage["completion_tokens"],

            total_tokens=usage["total_tokens"],

            status="SUCCESS"

        )

        self.db.add(trace)
        print("Worker Session :", self.db)
        print("Contract Session :", contract._sa_instance_state.session)
        print("Same Session :", self.db == contract._sa_instance_state.session)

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
        print("Worker Session :", self.db)
        print("Contract Session :", contract._sa_instance_state.session)
        print("Same Session :", self.db == contract._sa_instance_state.session)

        self.db.commit()

        self.db.refresh(audit)

        return audit
    


    def process(self, contract):

        try:

            prompt = self.build_prompt(contract)

            response = self.llm.generate(

                prompt=prompt,

                provider="groq",

                temperature=0.2,

                max_tokens=1200,

            )

            usage = response["usage"]

            self.create_trace(

                contract,

                usage,

            )

            self.create_audit(

                contract,

                "Worker Processing",

                "AI analysis completed."

            )

            contract = self.db.merge(contract)

            analysis = response["content"]

            contract.worker_output = analysis

           
            vendor = re.search(
    r"Vendor Name.*?\n+\s*([^\n]+)",
    analysis,
    re.IGNORECASE | re.DOTALL,
)
            if vendor:
                 contract.vendor_name = vendor.group(1).strip()
    
            else:
                     
                     contract.vendor_name = "NOT FOUND"


    
            ctype = re.search(r"Contract Type:\*?\*?\s*\n?([^\n*]+)", analysis)
            if ctype:
                 contract.contract_type = ctype.group(1).strip()
    

            risk = re.search(r"Risk Level:\*?\*?\s*\n?([^\n*]+)", analysis)
            if risk:
                     contract.risk_level = risk.group(1).strip()


            confidence = re.search(r"Confidence Score:\*?\*?\s*\n?(\d+)", analysis)
            if confidence:
                     contract.confidence_score = float(confidence.group(1))

    


            contract.review_status = "COMPLETED"

            contract.updated_at = datetime.utcnow()
            print("Worker Session :", self.db)
            print("Contract Session :", contract._sa_instance_state.session)
            print("Same Session :", self.db == contract._sa_instance_state.session)

            self.db.commit()
   

            return {

                "success": True,

                "contract": contract,

                "analysis": response["content"],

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

        agent = WorkerAgent()

        result = agent.process(contract)

        print("=" * 60)

        print("WORKER AGENT RESULT")

        print("=" * 60)

        print(result)

        agent.close()

    db.close()
    
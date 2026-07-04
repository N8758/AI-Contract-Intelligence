import uuid
from datetime import datetime
from typing import Dict, Any

from sqlalchemy.orm import Session

from backend.database.session import SessionLocal
from backend.models.contract import Contract
from backend.models.audit import Audit
from backend.models.exception import ExceptionRecord
from backend.parser.extractor import DocumentExtractor
from backend.llm.router import LLMRouter
from backend.llm.token_counter import TokenCounter


class IntakeAgent:

    def __init__(self):

        self.db: Session = SessionLocal()

        self.extractor = DocumentExtractor()

        self.llm = LLMRouter()

        self.token_counter = TokenCounter()

        self.agent_name = "Intake Agent"

        self.agent_role = "Parser"

    def validate_document(
        self,
        document: Dict[str, Any]
    ):

        errors = []

        if not document:
            errors.append("Document is empty.")

        if "contract" not in document:
            errors.append("Contract section missing.")

        if "metadata" not in document:
            errors.append("Metadata missing.")

        return errors

    def create_contract_record(
        self,
        data: Dict[str, Any]
    ):

        contract = Contract(

            contract_number=str(uuid.uuid4())[:12],

            vendor_name="Unknown Vendor",

            contract_title=data["contract"]["file_name"],

            contract_type="General",

            source_type="PDF",

            source_file=data["contract"]["file_name"],

            owner="System",

            status="received",

            approval_status="pending",

            review_status="pending",

            confidence_score=0,

            contract_value=0,

            currency="USD",

            summary=data["contract"]["content"][:500],

            notes="Created by Intake Agent"

        )

        self.db.add(contract)

        self.db.commit()

        self.db.refresh(contract)

        return contract

    def create_exception(

        self,

        contract_id,

        reason,

        details

    ):

        exception = ExceptionRecord(

            contract_id=contract_id,

            reason_code="INTAKE_ERROR",

            severity="HIGH",

            exception_type="Validation",

            status="OPEN",

            detected_by=self.agent_name,

            details=details,

        )

        self.db.add(exception)

        self.db.commit()

        self.db.refresh(exception)

        return exception

    def create_audit(

        self,

        contract_id,

        action,

        status,

        details

    ):
        
        

        audit = Audit(

            contract_id=contract_id,

            agent_name=self.agent_name,

            agent_role=self.agent_role,

            action=action,

            status=status,

            details=details,

        )

        self.db.add(audit)

        self.db.commit()

        self.db.refresh(audit)

        return audit
    
    def process_document(
        self,
        pdf_file=None,
        email_file=None,
        json_file=None,
    ):

        data = self.extractor.extract(
            pdf_file=pdf_file,
            email_file=email_file,
            json_file=json_file,
        )

        errors = self.validate_document(data)

        if errors:

            return {
                "success": False,
                "errors": errors,
            }

        contract = self.create_contract_record(data)

        prompt = f"""
You are an AI Contract Intake Agent.

Summarize the following contract.

Contract Text:

{data["contract"]["content"]}

Return:

1. Contract Summary

2. Vendor Name

3. Risk Level

4. Contract Type

5. Important Clauses
"""

        response = self.llm.generate(

            prompt=prompt,

            provider="groq"

        )

        usage = self.token_counter.count_total_tokens(

            prompt,

            response["content"]

        )

        contract.summary = response["content"]

        contract.confidence_score = 95

        self.db.commit()

        self.create_audit(

            contract.id,

            "Contract Intake",

            "SUCCESS",

            "Contract successfully processed."

        )

        return {

            "success": True,

            "contract_id": str(contract.id),

            "summary": response["content"],

            "usage": usage,

            "contract": contract

        }

    def handle_failure(

        self,

        contract_id,

        error

    ):

        self.create_exception(

            contract_id,

            "INTAKE_FAILURE",

            str(error)

        )

        self.create_audit(

            contract_id,

            "Contract Intake",

            "FAILED",

            str(error)

        )

        return {

            "success": False,

            "error": str(error)

        }
    

    def run(
        self,
        pdf_file=None,
        email_file=None,
        json_file=None,
    ):

        contract_id = None

        try:

            result = self.process_document(
                pdf_file=pdf_file,
                email_file=email_file,
                json_file=json_file,
            )

            if result["success"]:

                return result

            return result

        except Exception as e:

            if contract_id:

                return self.handle_failure(
                    contract_id,
                    e,
                )

            return {

                "success": False,

                "error": str(e)

            }

    def close(self):

        self.db.close()
    
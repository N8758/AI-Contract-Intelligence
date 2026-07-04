from datetime import datetime

from backend.database.session import SessionLocal

from backend.models.audit import Audit
from backend.models.approval import Approval


class ApprovalAgent:

    def __init__(self):

        self.db = SessionLocal()

        self.agent_name = "Approval Agent"

        self.agent_role = "Approver"

    def create_audit(

        self,

        contract,

        action,

        status,

        details,

    ):

        audit = Audit(

            contract_id=contract.id,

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

    def create_approval(

        self,

        contract,

        approver,

        decision,

        comments,

    ):

        print("CREATING APPROVAL...")

        approval = Approval(

            contract_id=contract.id,

            reviewer_id=None,

            approval_level="Level 1",

            approval_role=approver,

            status=decision,

            decision=decision,

            comments=comments,

            approved_at=datetime.utcnow(),

        )

        self.db.add(approval)

        self.db.commit()

        self.db.refresh(approval)

        return approval
        

    def approve(

        self,

        contract,

        verifier_result,

    ):

        try:

            decision = verifier_result.get(

                "decision",

                "REJECT"

            )

            comments = verifier_result.get(

                "verification",

                ""

            )

            approval = self.create_approval(

                contract,

                approver="Approval Agent",

                decision=decision,

                comments=comments,

            )

            contract = self.db.merge(contract)
            if decision == "APPROVE":

                contract.approval_status = "APPROVED"

                contract.status = "READY_FOR_DELIVERY"

                audit_status = "SUCCESS"

            else:

                contract.approval_status = "REJECTED"

                contract.status = "REJECTED"

                audit_status = "FAILED"

            contract.updated_at = datetime.utcnow()

            self.db.commit()

            self.create_audit(

                contract,

                action="Approval Review",

                status=audit_status,

                details=f"Decision : {decision}",

            )

            return {

                "success": True,

                "decision": decision,

                "approval": approval,

                "contract": contract,

            }

        except Exception as e:

            self.db.rollback()

            return {

                "success": False,

                "error": str(e),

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

        verifier_result = {

            "decision": "APPROVE",

            "verification": """
Worker output verified successfully.

Risk Level : LOW

Confidence : 98%

Decision : APPROVE
"""

        }

        approval_agent = ApprovalAgent()

        result = approval_agent.approve(

            contract,

            verifier_result,

        )

        print("=" * 60)

        print("APPROVAL AGENT RESULT")

        print("=" * 60)

        print(result)

        approval_agent.close()

    db.close()
from backend.agents.approval_agent import ApprovalAgent
from backend.agents.exception_agent import ExceptionAgent


class ApprovalWorkflow:

    def __init__(self):

        self.approval = ApprovalAgent()

        self.exception = ExceptionAgent()

    def execute(

        self,

        contract,

        verifier_result,

    ):

        print("=" * 60)

        print("APPROVAL WORKFLOW STARTED")

        print("=" * 60)

        approval_result = self.approval.approve(

            contract,

            verifier_result,

        )

        if not approval_result["success"]:

            self.exception.handle(

                contract.id,

                "APPROVAL_FAILED",

                approval_result["error"],

            )

            return {

                "success": False,

                "stage": "APPROVAL",

                "result": approval_result,

            }
        print("Approval Agent Completed")

        if approval_result["decision"] == "APPROVE":

            print("Contract Approved")

        else:

            print("Contract Rejected")

        return {

            "success": True,

            "message": "Approval Workflow Completed.",

            "contract": contract,

            "approval": approval_result,

        }
    def close(self):

        self.approval.close()

        self.exception.close()


if __name__ == "__main__":

    from backend.database.session import SessionLocal
    from backend.models.contract import Contract

    db = SessionLocal()

    contract = db.query(Contract).first()

    if contract:

        workflow = ApprovalWorkflow()

        verifier_result = {

            "decision": "APPROVE",

            "verification": "Verified successfully."

        }

        result = workflow.execute(

            contract,

            verifier_result,

        )

        print(result)

        workflow.close()

    db.close()
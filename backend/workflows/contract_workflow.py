from backend.agents.intake_agent import IntakeAgent
from backend.agents.worker_agent import WorkerAgent
from backend.agents.verifier_agent import VerifierAgent
from backend.agents.approval_agent import ApprovalAgent
from backend.agents.exception_agent import ExceptionAgent


class ContractWorkflow:

    def __init__(self):

        self.intake = IntakeAgent()

        self.worker = WorkerAgent()

        self.verifier = VerifierAgent()

        self.approval = ApprovalAgent()

        self.exception = ExceptionAgent()

    def execute(

        self,

        pdf_file,

        email_file,

        json_file,

    ):

        print("=" * 60)

        print("CONTRACT WORKFLOW STARTED")

        print("=" * 60)

        intake_result = self.intake.run(

            pdf_file=pdf_file,

            email_file=email_file,

            json_file=json_file,

        )

        if not intake_result["success"]:

            return {

                "success": False,

                "stage": "INTAKE",

                "result": intake_result,

            }

        contract = intake_result["contract"]
        print("Intake Agent Completed")

        worker_result = self.worker.process(

            contract

        )

        if not worker_result["success"]:

            self.exception.handle(

                contract.id,

                "WORKER_FAILED",

                worker_result["error"],

            )

            return {

                "success": False,

                "stage": "WORKER",

                "result": worker_result,

            }

        print("Worker Agent Completed")

        verifier_result = self.verifier.verify(

            contract,

            worker_result,

        )

        if not verifier_result["success"]:

            self.exception.handle(

                contract.id,

                "VERIFIER_FAILED",

                verifier_result["error"],

            )

            return {

                "success": False,

                "stage": "VERIFIER",

                "result": verifier_result,

            }

        print("Verifier Agent Completed")
        approval_result = self.approval.approve(

            contract,

            verifier_result,

        )

        if not approval_result["success"]:

            return {

                "success": False,

                "stage": "APPROVAL",

                "result": approval_result,

            }

        print("Approval Agent Completed")

        print("=" * 60)

        print("CONTRACT WORKFLOW COMPLETED")

        print("=" * 60)

        return {

            "success": True,

            "message": "Contract Workflow Completed Successfully.",

            "contract": contract,

            "intake": intake_result,

            "worker": worker_result,

            "verifier": verifier_result,

            "approval": approval_result,

        }

    def close(self):

        self.intake.close()

        self.worker.close()

        self.verifier.close()

        self.approval.close()

        self.exception.close()


if __name__ == "__main__":

    workflow = ContractWorkflow()

    try:

        result = workflow.execute(

            pdf_file="data/contracts/sample.pdf",

            email_file="data/emails/sample.eml",

            json_file="data/json/sample.json",

        )

        print("=" * 60)

        print("FINAL WORKFLOW RESULT")

        print("=" * 60)

        print(result)

    except Exception as e:

        print("=" * 60)

        print("WORKFLOW FAILED")

        print("=" * 60)

        print(str(e))

    finally:

        workflow.close()

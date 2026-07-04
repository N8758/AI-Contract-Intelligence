from backend.agents.intake_agent import IntakeAgent
from backend.agents.worker_agent import WorkerAgent
from backend.agents.verifier_agent import VerifierAgent
from backend.agents.approval_agent import ApprovalAgent
from backend.agents.exception_agent import ExceptionAgent


class OrchestratorAgent:
    def __init__(self):
        self.intake = IntakeAgent()
        self.worker = WorkerAgent()
        self.verifier = VerifierAgent()
        self.approval = ApprovalAgent()
        self.exception = ExceptionAgent()

        self.agent_name = "Orchestrator Agent"

    def run_pipeline(
        self,
        pdf_file=None,
        email_file=None,
        json_file=None,
    ):
        print("=" * 60)
        print("Starting Multi-Agent Pipeline")
        print("=" * 60)

        # ---------------- Intake ----------------
        intake_result = self.intake.run(
            pdf_file=pdf_file,
            email_file=email_file,
            json_file=json_file,
        )

        if not intake_result.get("success", False):
            return {
                "success": False,
                "stage": "Intake",
                "result": intake_result,
            }

        contract = intake_result["contract"]

        # ---------------- Worker ----------------
        worker_result = self.worker.process(contract)

        if not worker_result.get("success", False):
            self.exception.handle(
                contract.id,
                worker_result.get("error", "Unknown Worker Error"),
            )

            return {
                "success": False,
                "stage": "Worker",
                "result": worker_result,
            }

        # ---------------- Verifier ----------------
        verifier_result = self.verifier.verify(
            contract,
            worker_result,
        )

        if not verifier_result.get("success", False):
            self.exception.handle(
                contract.id,
                verifier_result.get("error", "Verification Failed"),
            )

            return {
                "success": False,
                "stage": "Verifier",
                "result": verifier_result,
            }

        # ---------------- Approval ----------------
        approval_result = self.approval.approve(
            contract,
            verifier_result,
        )

        if not approval_result.get("success", False):
            return {
                "success": False,
                "stage": "Approval",
                "result": approval_result,
            }

        print("\nPipeline completed successfully.\n")

        return {
            "success": True,
            "message": "Pipeline completed successfully.",
            "contract": contract,
            "intake": intake_result,
            "worker": worker_result,
            "verifier": verifier_result,
            "approval": approval_result,
        }

    def close(self):
        """
        Close all agents if they implement a close() method.
        """
        for agent in [
            self.intake,
            self.worker,
            self.verifier,
            self.approval,
            self.exception,
        ]:
            if hasattr(agent, "close"):
                try:
                    agent.close()
                except Exception:
                    pass

        print("All agents closed.")


if __name__ == "__main__":
    orchestrator = OrchestratorAgent()

    try:
        result = orchestrator.run_pipeline(
            pdf_file="data/contracts/sample.pdf",
            email_file="data/emails/sample.eml",
            json_file="data/json/sample.json",
        )

        print("=" * 60)
        print("FINAL RESULT")
        print("=" * 60)
        print(result)

    except Exception as e:
        print("=" * 60)
        print("PIPELINE FAILED")
        print("=" * 60)
        print(str(e))

    finally:
        orchestrator.close()
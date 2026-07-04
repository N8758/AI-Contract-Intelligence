from datetime import datetime

from backend.agents.replay_agent import ReplayAgent
from backend.agents.exception_agent import ExceptionAgent


class DeliveryWorkflow:

    def __init__(self):

        self.replay = ReplayAgent()

        self.exception = ExceptionAgent()

    def execute(

        self,

        contract,

    ):

        print("=" * 60)

        print("DELIVERY WORKFLOW STARTED")

        print("=" * 60)

        if contract.approval_status != "APPROVED":

            self.exception.handle(

                contract.id,

                "NOT_APPROVED",

                "Contract is not approved for delivery.",

            )

            return {

                "success": False,

                "message": "Contract not approved."

            }

        replay_result = self.replay.replay(

            contract.id

        )

        if not replay_result["success"]:

            return replay_result
        delivery_package = {

            "contract_id": str(contract.id),

            "contract_number": contract.contract_number,

            "vendor": contract.vendor_name,

            "title": contract.contract_title,

            "status": contract.status,

            "approval_status": contract.approval_status,

            "generated_at": datetime.utcnow(),

            "summary": contract.summary,

            "worker_output": contract.worker_output,

            "verifier_output": contract.verifier_output,

            "replay": replay_result,

        }

        print("Delivery Package Created")

        return {

            "success": True,

            "message": "Delivery completed successfully.",

            "delivery": delivery_package,

        }
    def close(self):

        self.replay.close()

        self.exception.close()


if __name__ == "__main__":

    from backend.database.session import SessionLocal
    from backend.models.contract import Contract

    db = SessionLocal()

    contract = db.query(Contract).first()

    if contract:

        workflow = DeliveryWorkflow()

        result = workflow.execute(

            contract

        )

        print("=" * 60)

        print("DELIVERY RESULT")

        print("=" * 60)

        print(result)

        workflow.close()

    db.close()
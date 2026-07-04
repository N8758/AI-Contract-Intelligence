from datetime import datetime

from backend.database.session import SessionLocal

from backend.models.exception import ExceptionRecord
from backend.models.audit import Audit


class ExceptionAgent:

    def __init__(self):

        self.db = SessionLocal()

        self.agent_name = "Exception Agent"

        self.agent_role = "Failure Handler"

    def create_exception(

        self,

        contract_id,

        reason,

        details,

        severity="HIGH",

    ):

        exception = ExceptionRecord(

            contract_id=contract_id,

            reason_code=reason,

            severity=severity,

            exception_type="SYSTEM",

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

        details,

    ):

        audit = Audit(

            contract_id=contract_id,

            agent_name=self.agent_name,

            agent_role=self.agent_role,

            action="Exception Handling",

            status="FAILED",

            details=details,

        )

        self.db.add(audit)

        self.db.commit()

        self.db.refresh(audit)

        return audit
    

    def handle(

        self,

        contract_id,

        reason,

        details="",

        severity="HIGH",

    ):
        
        print("EXCEPTION AGENT STARTED")

        try:

            exception = self.create_exception(

                contract_id=contract_id,

                reason=reason,

                details=details,

                severity=severity,

            )

            self.create_audit(

                contract_id=contract_id,

                details=details,

            )

            return {

                "success": True,

                "exception_id": str(exception.id),

                "status": exception.status,

                "reason": exception.reason_code,

                "severity": exception.severity,

                "message": "Exception recorded successfully.",

            }

        except Exception as e:

            print("EXCEPTION ERROR:", e)

            self.db.rollback()

            return {

                "success": False,

                "error": str(e),

            }

    def resolve(

        self,

        exception_id,

        resolution_notes="Resolved manually.",

    ):

        try:

            exception = (

                self.db.query(ExceptionRecord)

                .filter(ExceptionRecord.id == exception_id)

                .first()

            )

            if exception is None:

                return {

                    "success": False,

                    "error": "Exception not found."

                }

            exception.status = "RESOLVED"

            exception.resolution_notes = resolution_notes

            exception.resolved_at = datetime.utcnow()

            self.db.commit()

            self.db.refresh(exception)

            return {

                "success": True,

                "message": "Exception resolved successfully.",

                "exception": exception,

            }

        except Exception as e:
            print("EXCEPTION ERROR:", e)

            self.db.rollback()

            return {

                "success": False,

                "error": str(e),

            }
    def close(self):

        self.db.close()


if __name__ == "__main__":

    exception_agent = ExceptionAgent()

    result = exception_agent.handle(

        contract_id=None,

        reason="TEST_EXCEPTION",

        details="This is a sample exception generated for testing.",

        severity="HIGH",

    )

    print("=" * 60)

    print("EXCEPTION AGENT RESULT")

    print("=" * 60)

    print(result)

    if result["success"]:

        print("\nException successfully recorded.")

    exception_agent.close()
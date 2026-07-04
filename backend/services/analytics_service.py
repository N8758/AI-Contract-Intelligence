from typing import Dict

from sqlalchemy import func

from backend.database.session import SessionLocal

from backend.models.contract import Contract
from backend.models.audit import Audit
from backend.models.approval import Approval
from backend.models.exception import ExceptionRecord
from backend.models.trace import AgentTrace


class AnalyticsService:

    def __init__(self):

        self.db = SessionLocal()

    def total_contracts(self) -> int:

        return self.db.query(

            Contract

        ).count()

    def total_approvals(self) -> int:

        return self.db.query(

            Approval

        ).count()

    def total_audits(self) -> int:

        return self.db.query(

            Audit

        ).count()

    def total_exceptions(self) -> int:

        return self.db.query(

            ExceptionRecord

        ).count()

    def total_traces(self) -> int:

        return self.db.query(

            AgentTrace

        ).count()
    def contract_statistics(

        self,

    ) -> Dict:

        return {

            "total": self.total_contracts(),

            "approved": self.db.query(Contract).filter(
                Contract.approval_status == "APPROVED"
            ).count(),

            "pending": self.db.query(Contract).filter(
                Contract.approval_status == "PENDING"
            ).count(),

            "rejected": self.db.query(Contract).filter(
                Contract.approval_status == "REJECTED"
            ).count(),

        }


    def approval_statistics(

        self,

    ) -> Dict:

        return {

            "total": self.total_approvals(),

            "approved": self.db.query(Approval).filter(
                Approval.status == "Approved"
            ).count(),

            "pending": self.db.query(Approval).filter(
                Approval.status == "Pending"
            ).count(),

            "rejected": self.db.query(Approval).filter(
                Approval.status == "Rejected"
            ).count(),

        }


    def ai_statistics(

        self,

    ) -> Dict:

        total_tokens = self.db.query(
            func.sum(AgentTrace.total_tokens)
        ).scalar() or 0

        total_cost = self.db.query(
            func.sum(AgentTrace.cost_usd)
        ).scalar() or 0

        average_latency = self.db.query(
            func.avg(AgentTrace.latency_ms)
        ).scalar() or 0

        return {

            "total_traces": self.total_traces(),

            "total_tokens": int(total_tokens),

            "total_cost_usd": round(total_cost, 6),

            "average_latency_ms": round(average_latency, 2),

        }


    def confidence_summary(

        self,

    ) -> Dict:

        average = self.db.query(
            func.avg(Contract.confidence_score)
        ).scalar() or 0

        highest = self.db.query(
            func.max(Contract.confidence_score)
        ).scalar() or 0

        lowest = self.db.query(
            func.min(Contract.confidence_score)
        ).scalar() or 0

        return {

            "average_confidence": round(average, 2),

            "highest_confidence": highest,

            "lowest_confidence": lowest,

        }


    def dashboard(

        self,

    ) -> Dict:

        return {

            "contracts": self.contract_statistics(),

            "approvals": self.approval_statistics(),

            "ai": self.ai_statistics(),

            "confidence": self.confidence_summary(),

            "audits": self.total_audits(),

            "exceptions": self.total_exceptions(),

        }
    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    service = AnalyticsService()

    print("=" * 60)

    print("ANALYTICS SERVICE TEST")

    print("=" * 60)

    print()

    print("Dashboard")

    print(

        service.dashboard()

    )

    print()

    print("Contract Statistics")

    print(

        service.contract_statistics()

    )

    print()

    print("Approval Statistics")

    print(

        service.approval_statistics()

    )

    print()

    print("AI Statistics")

    print(

        service.ai_statistics()

    )

    print()

    print("Confidence Summary")

    print(

        service.confidence_summary()

    )

    print()

    print("Total Contracts :",

          service.total_contracts())

    print("Total Approvals :",

          service.total_approvals())

    print("Total Audits :",

          service.total_audits())

    print("Total Exceptions :",

          service.total_exceptions())

    print("Total Agent Traces :",

          service.total_traces())

    service.close()
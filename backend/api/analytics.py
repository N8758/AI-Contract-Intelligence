from fastapi import APIRouter
from sqlalchemy import func

from backend.database.session import SessionLocal

from backend.models.contract import Contract
from backend.models.approval import Approval
from backend.models.audit import Audit
from backend.models.exception import ExceptionRecord
from backend.models.trace import AgentTrace


router = APIRouter()


@router.get("/")
def analytics_dashboard():

    db = SessionLocal()

    try:

        total_contracts = db.query(Contract).count()

        approved_contracts = db.query(Contract).filter(
            Contract.approval_status == "APPROVED"
        ).count()

        pending_contracts = db.query(Contract).filter(
            Contract.approval_status == "PENDING"
        ).count()

        rejected_contracts = db.query(Contract).filter(
            Contract.approval_status == "REJECTED"
        ).count()

        total_audits = db.query(Audit).count()

        total_traces = db.query(AgentTrace).count()

        total_exceptions = db.query(ExceptionRecord).count()

        avg_confidence = db.query(
            func.avg(Contract.confidence_score)
        ).scalar()

        total_cost = db.query(
            func.sum(AgentTrace.cost_usd)
        ).scalar()

        total_tokens = db.query(
            func.sum(AgentTrace.total_tokens)
        ).scalar()

        return {

            "success": True,

            "analytics": {

                "contracts": {

                    "total": total_contracts,

                    "approved": approved_contracts,

                    "pending": pending_contracts,

                    "rejected": rejected_contracts,

                },

                "audit_logs": total_audits,

                "agent_traces": total_traces,

                "exceptions": total_exceptions,

                "average_confidence": round(avg_confidence or 0, 2),

                "total_ai_cost_usd": round(total_cost or 0, 6),

                "total_tokens": total_tokens or 0,

            }

        }

    finally:

        db.close()


@router.get("/contracts")

def contract_statistics():

    db = SessionLocal()

    try:

        contracts = db.query(Contract).all()

        return {

            "success": True,

            "count": len(contracts),

            "contracts": [

                {

                    "id": str(contract.id),

                    "contract_number": contract.contract_number,

                    "vendor": contract.vendor_name,

                    "title": contract.contract_title,

                    "status": contract.status,

                    "approval_status": contract.approval_status,

                    "review_status": contract.review_status,

                    "confidence": contract.confidence_score,

                }

                for contract in contracts

            ]

        }

    finally:

        db.close()


@router.get("/cost")

def ai_cost():

    db = SessionLocal()

    try:

        traces = db.query(AgentTrace).all()

        total_cost = sum(trace.cost_usd for trace in traces)

        total_tokens = sum(trace.total_tokens for trace in traces)

        return {

            "success": True,

            "total_cost_usd": round(total_cost, 6),

            "total_tokens": total_tokens,

            "total_calls": len(traces),

        }

    finally:

        db.close()
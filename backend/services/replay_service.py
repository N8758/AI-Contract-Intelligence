from typing import Dict, Any
from uuid import UUID

from backend.database.session import SessionLocal
from backend.models.audit import Audit
from backend.models.trace import AgentTrace


class ReplayService:

    def __init__(self):

        self.db = SessionLocal()

    def get_audit_logs(

        self,

        contract_id: UUID,

    ):

        return (

            self.db.query(Audit)

            .filter(

                Audit.contract_id == contract_id

            )

            .order_by(

                Audit.created_at.asc()

            )

            .all()

        )

    def get_agent_traces(

        self,

        contract_id: UUID,

    ):

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.contract_id == contract_id

            )

            .order_by(

                AgentTrace.created_at.asc()

            )

            .all()

        )
    def build_replay(

        self,

        contract_id: UUID,

    ) -> Dict[str, Any]:

        audits = self.get_audit_logs(

            contract_id,

        )

        traces = self.get_agent_traces(

            contract_id,

        )

        timeline = []

        total_input_tokens = 0

        total_output_tokens = 0

        total_tokens = 0

        total_cost = 0.0

        for audit in audits:

            timeline.append(

                {

                    "type": "AUDIT",

                    "timestamp": audit.created_at,

                    "agent": audit.agent_name,

                    "role": audit.agent_role,

                    "action": audit.action,

                    "status": audit.status,

                    "details": audit.details,

                }

            )

        for trace in traces:

            timeline.append(

                {

                    "type": "TRACE",

                    "timestamp": trace.created_at,

                    "agent": trace.agent_name,

                    "role": trace.agent_role,

                    "model": trace.model_name,

                    "step": trace.step_number,

                    "status": trace.status,

                    "latency_ms": trace.latency_ms,

                    "tokens": {

                        "input": trace.input_tokens,

                        "output": trace.output_tokens,

                        "total": trace.total_tokens,

                    },

                    "cost_usd": trace.cost_usd,

                }

            )

            total_input_tokens += trace.input_tokens or 0

            total_output_tokens += trace.output_tokens or 0

            total_tokens += trace.total_tokens or 0

            total_cost += trace.cost_usd or 0

        timeline.sort(

            key=lambda x: x["timestamp"]

        )

        return {

            "contract_id": str(contract_id),

            "timeline": timeline,

            "audit_count": len(audits),

            "trace_count": len(traces),

            "token_usage": {

                "input_tokens": total_input_tokens,

                "output_tokens": total_output_tokens,

                "total_tokens": total_tokens,

            },

            "total_cost_usd": round(

                total_cost,

                6,

            ),

        }
    def export_replay(

        self,

        contract_id: UUID,

    ) -> Dict[str, Any]:

        return self.build_replay(

            contract_id,

        )


    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    from backend.models.contract import Contract

    db = SessionLocal()

    contract = (

        db.query(Contract)

        .first()

    )

    if contract is None:

        print("=" * 60)

        print("NO CONTRACT FOUND")

        print("=" * 60)

    else:

        service = ReplayService()

        replay = service.export_replay(

            contract.id,

        )

        print("=" * 60)

        print("REPLAY SERVICE TEST")

        print("=" * 60)

        print(replay)

        service.close()

    db.close()
from backend.database.session import SessionLocal

from backend.models.audit import Audit
from backend.models.trace import AgentTrace


class ReplayAgent:

    def __init__(self):

        self.db = SessionLocal()

        self.agent_name = "Replay Agent"

        self.agent_role = "Replay Service"

    def get_audit_logs(

        self,

        contract_id,

    ):

        audits = (

            self.db.query(Audit)

            .filter(Audit.contract_id == contract_id)

            .order_by(Audit.created_at.asc())

            .all()

        )

        return audits

    def get_agent_traces(

        self,

        contract_id,

    ):

        traces = (

            self.db.query(AgentTrace)

            .filter(AgentTrace.contract_id == contract_id)

            .order_by(AgentTrace.created_at.asc())

            .all()

        )

        return traces
    
    def replay(

        self,

        contract_id,

    ):

        try:

            audits = self.get_audit_logs(

                contract_id,

            )

            traces = self.get_agent_traces(

                contract_id,

            )

            timeline = []

            total_prompt_tokens = 0

            total_completion_tokens = 0

            total_tokens = 0

            total_cost = 0

            for audit in audits:

                timeline.append(

                    {

                        "type": "AUDIT",

                        "agent": audit.agent_name,

                        "action": audit.action,

                        "status": audit.status,

                        "details": audit.details,

                        "created_at": audit.created_at,

                    }

                )

            for trace in traces:

                timeline.append(

                    {

                        "type": "TRACE",

                        "agent": trace.agent_name,

                        "step": trace.step_number,

                        "status": trace.status,

                        "model": trace.model_name,

                        "tokens": trace.total_tokens,

                        "cost": trace.cost_usd,

                        "created_at": trace.created_at,

                    }

                )

                total_prompt_tokens += trace.input_tokens

                total_completion_tokens += trace.output_tokens

                total_tokens += trace.total_tokens

                total_cost += trace.cost_usd

            timeline.sort(

                key=lambda item: item["created_at"]

            )

            return {

                "success": True,

                "contract_id": str(contract_id),

                "timeline": timeline,

                "audit_count": len(audits),

                "trace_count": len(traces),

                "token_usage": {

                    "prompt_tokens": total_prompt_tokens,

                    "completion_tokens": total_completion_tokens,

                    "total_tokens": total_tokens,

                },

                "total_cost": round(total_cost, 6),

            }

        except Exception as e:

            return {

                "success": False,

                "error": str(e),

            }
    def export_replay(

        self,

        contract_id,

    ):

        return self.replay(

            contract_id,

        )

    def close(self):

        self.db.close()


if __name__ == "__main__":

    from backend.models.contract import Contract

    db = SessionLocal()

    contract = db.query(Contract).first()

    if contract is None:

        print("No contract found in database.")

    else:

        replay_agent = ReplayAgent()

        result = replay_agent.replay(

            contract.id,

        )

        print("=" * 60)

        print("REPLAY AGENT RESULT")

        print("=" * 60)

        print(result)

        replay_agent.close()

    db.close()
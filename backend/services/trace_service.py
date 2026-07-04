from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from backend.database.session import SessionLocal
from backend.models.trace import AgentTrace


class TraceService:

    def __init__(self):

        self.db: Session = SessionLocal()

    def get_all(self) -> List[AgentTrace]:

        return (

            self.db.query(AgentTrace)

            .order_by(AgentTrace.created_at.desc())

            .all()

        )

    def get_by_id(

        self,

        trace_id: UUID,

    ) -> Optional[AgentTrace]:

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.id == trace_id

            )

            .first()

        )

    def create(

        self,

        trace: AgentTrace,

    ) -> AgentTrace:

        self.db.add(

            trace

        )

        self.db.commit()

        self.db.refresh(

            trace

        )

        return trace

    def update(

        self,

        trace_id: UUID,

        data: dict,

    ) -> Optional[AgentTrace]:

        trace = self.get_by_id(

            trace_id

        )

        if trace is None:

            return None

        for key, value in data.items():

            if hasattr(trace, key):

                setattr(

                    trace,

                    key,

                    value,

                )

        self.db.commit()

        self.db.refresh(

            trace

        )

        return trace
    def delete(

        self,

        trace_id: UUID,

    ) -> bool:

        trace = self.get_by_id(

            trace_id,

        )

        if trace is None:

            return False

        self.db.delete(

            trace,

        )

        self.db.commit()

        return True


    def get_by_contract(

        self,

        contract_id: UUID,

    ) -> List[AgentTrace]:

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.contract_id == contract_id

            )

            .order_by(

                AgentTrace.created_at.desc()

            )

            .all()

        )


    def get_by_agent(

        self,

        agent_name: str,

    ) -> List[AgentTrace]:

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.agent_name == agent_name

            )

            .order_by(

                AgentTrace.created_at.desc()

            )

            .all()

        )


    def get_success_traces(

        self,

    ) -> List[AgentTrace]:

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.status == "SUCCESS"

            )

            .order_by(

                AgentTrace.created_at.desc()

            )

            .all()

        )


    def get_failed_traces(

        self,

    ) -> List[AgentTrace]:

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.status == "FAILED"

            )

            .order_by(

                AgentTrace.created_at.desc()

            )

            .all()

        )


    def calculate_total_tokens(

        self,

    ) -> int:

        traces = self.db.query(

            AgentTrace

        ).all()

        return sum(

            trace.total_tokens or 0

            for trace in traces

        )


    def calculate_total_cost(

        self,

    ) -> float:

        traces = self.db.query(

            AgentTrace

        ).all()

        return round(

            sum(

                trace.cost_usd or 0

                for trace in traces

            ),

            6,

        )
    
    def count(

        self,

    ) -> int:

        return self.db.query(

            AgentTrace

        ).count()


    def count_success(

        self,

    ) -> int:

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.status == "SUCCESS"

            )

            .count()

        )


    def count_failed(

        self,

    ) -> int:

        return (

            self.db.query(AgentTrace)

            .filter(

                AgentTrace.status == "FAILED"

            )

            .count()

        )


    def get_average_latency(

        self,

    ) -> float:

        traces = self.db.query(

            AgentTrace

        ).all()

        if not traces:

            return 0.0

        total_latency = sum(

            trace.latency_ms or 0

            for trace in traces

        )

        return round(

            total_latency / len(traces),

            2,

        )


    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    service = TraceService()

    print("=" * 60)

    print("TRACE SERVICE TEST")

    print("=" * 60)

    print(

        "Total Traces :",

        service.count(),

    )

    print(

        "Successful Traces :",

        service.count_success(),

    )

    print(

        "Failed Traces :",

        service.count_failed(),

    )

    print(

        "Total Tokens :",

        service.calculate_total_tokens(),

    )

    print(

        "Total Cost (USD) :",

        service.calculate_total_cost(),

    )

    print(

        "Average Latency (ms) :",

        service.get_average_latency(),

    )

    service.close()
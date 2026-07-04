from typing import Dict

from backend.database.session import SessionLocal
from backend.models.trace import AgentTrace


class CostService:

    def __init__(self):

        self.db = SessionLocal()

    def get_all_traces(self):

        return (

            self.db.query(AgentTrace)

            .all()

        )

    def calculate_total_cost(self) -> float:

        traces = self.get_all_traces()

        return round(

            sum(

                trace.cost_usd or 0

                for trace in traces

            ),

            6,

        )

    def calculate_total_tokens(self) -> int:

        traces = self.get_all_traces()

        return sum(

            trace.total_tokens or 0

            for trace in traces

        )

    def calculate_prompt_tokens(self) -> int:

        traces = self.get_all_traces()

        return sum(

            trace.input_tokens or 0

            for trace in traces

        )

    def calculate_completion_tokens(self) -> int:

        traces = self.get_all_traces()

        return sum(

            trace.output_tokens or 0

            for trace in traces

        )
    def get_cost_summary(

        self,

    ) -> Dict:

        return {

            "total_cost_usd": self.calculate_total_cost(),

            "prompt_tokens": self.calculate_prompt_tokens(),

            "completion_tokens": self.calculate_completion_tokens(),

            "total_tokens": self.calculate_total_tokens(),

        }


    def get_average_cost(

        self,

    ) -> float:

        traces = self.get_all_traces()

        if not traces:

            return 0.0

        total = self.calculate_total_cost()

        return round(

            total / len(traces),

            6,

        )


    def get_average_latency(

        self,

    ) -> float:

        traces = self.get_all_traces()

        if not traces:

            return 0.0

        latency = sum(

            trace.latency_ms or 0

            for trace in traces

        )

        return round(

            latency / len(traces),

            2,

        )


    def get_cost_by_agent(

        self,

    ) -> Dict:

        traces = self.get_all_traces()

        summary = {}

        for trace in traces:

            agent = trace.agent_name

            if agent not in summary:

                summary[agent] = {

                    "cost_usd": 0.0,

                    "tokens": 0,

                    "calls": 0,

                }

            summary[agent]["cost_usd"] += trace.cost_usd or 0

            summary[agent]["tokens"] += trace.total_tokens or 0

            summary[agent]["calls"] += 1

        for agent in summary:

            summary[agent]["cost_usd"] = round(

                summary[agent]["cost_usd"],

                6,

            )

        return summary


    def get_token_summary(

        self,

    ) -> Dict:

        return {

            "prompt_tokens": self.calculate_prompt_tokens(),

            "completion_tokens": self.calculate_completion_tokens(),

            "total_tokens": self.calculate_total_tokens(),

        }
    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    service = CostService()

    print("=" * 60)

    print("COST SERVICE TEST")

    print("=" * 60)

    print(

        "Total Cost (USD):",

        service.calculate_total_cost(),

    )

    print(

        "Total Tokens:",

        service.calculate_total_tokens(),

    )

    print(

        "Prompt Tokens:",

        service.calculate_prompt_tokens(),

    )

    print(

        "Completion Tokens:",

        service.calculate_completion_tokens(),

    )

    print()

    print("Cost Summary")

    print(

        service.get_cost_summary()

    )

    print()

    print("Average Cost Per Call")

    print(

        service.get_average_cost()

    )

    print()

    print("Average Latency (ms)")

    print(

        service.get_average_latency()

    )

    print()

    print("Cost By Agent")

    print(

        service.get_cost_by_agent()

    )

    print()

    print("Token Summary")

    print(

        service.get_token_summary()

    )

    service.close()
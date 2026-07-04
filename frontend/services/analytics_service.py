from frontend.services.api import APIClient


class AnalyticsService:

    def __init__(self):

        self.api = APIClient()

    def get_dashboard(

        self,

    ):

        return self.api.get_analytics()

    def get_contracts(

        self,

    ):

        return self.api.get_contracts()

    def get_agent_health(

        self,

    ):

        return self.api.agent_health()

    def get_backend_health(

        self,

    ):

        return self.api.health()

    def refresh(

        self,

    ):

        return {

            "dashboard": self.get_dashboard(),

            "health": self.get_backend_health(),

            "agent": self.get_agent_health(),

        }
    def contract_metrics(

        self,

    ):

        dashboard = self.get_dashboard()

        if not dashboard.get(

            "success",

            False,

        ):

            return {}

        analytics = dashboard.get(

            "analytics",

            {},
        )

        return analytics.get(

            "contracts",

            {},
        )


    def ai_metrics(

        self,

    ):

        dashboard = self.get_dashboard()

        if not dashboard.get(

            "success",

            False,

        ):

            return {}

        analytics = dashboard.get(

            "analytics",

            {},
        )

        return {

            "total_tokens": analytics.get(

                "total_tokens",

                0,

            ),

            "total_ai_cost_usd": analytics.get(

                "total_ai_cost_usd",

                0,

            ),

            "average_confidence": analytics.get(

                "average_confidence",

                0,

            ),

        }


    def system_metrics(

        self,

    ):

        return {

            "backend": self.get_backend_health(),

            "agent": self.get_agent_health(),

        }


    def summary(

        self,

    ):

        dashboard = self.get_dashboard()

        contracts = self.get_contracts()

        return {

            "dashboard": dashboard,

            "contracts": contracts,

            "system": self.system_metrics(),

        }
if __name__ == "__main__":

    service = AnalyticsService()

    print("=" * 60)

    print("ANALYTICS SERVICE TEST")

    print("=" * 60)

    print()

    print("Backend Health")

    print(

        service.get_backend_health()

    )

    print()

    print("Agent Health")

    print(

        service.get_agent_health()

    )

    print()

    print("Dashboard")

    dashboard = service.get_dashboard()

    print(

        dashboard

    )

    print()

    print("Contract Metrics")

    print(

        service.contract_metrics()

    )

    print()

    print("AI Metrics")

    print(

        service.ai_metrics()

    )

    print()

    print("System Metrics")

    print(

        service.system_metrics()

    )

    print()

    print("=" * 60)

    print("SUMMARY")

    print("=" * 60)

    print(

        service.summary()

    )
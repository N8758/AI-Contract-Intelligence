import requests

from frontend.utils.config import API_BASE_URL

API_BASE_URL = API_BASE_URL


class APIClient:

    def __init__(self):

        self.base_url = API_BASE_URL

        self.timeout = 60

    def get(

        self,

        endpoint,

    ):

        try:

            response = requests.get(

                f"{self.base_url}{endpoint}",

                timeout=self.timeout,

            )

            response.raise_for_status()

            return response.json()

        except requests.RequestException as e:

            return {

                "success": False,

                "error": str(e),

            }

    def post(

        self,

        endpoint,

        data=None,

        json=None,

        files=None,

    ):

        try:

            response = requests.post(

                f"{self.base_url}{endpoint}",

                data=data,

                json=json,

                files=files,

                timeout=self.timeout,

            )

            response.raise_for_status()

            return response.json()

        except requests.RequestException as e:

            return {

                "success": False,

                "error": str(e),

            }

    def put(

        self,

        endpoint,

        json=None,

    ):

        try:

            response = requests.put(

                f"{self.base_url}{endpoint}",

                json=json,

                timeout=self.timeout,

            )

            response.raise_for_status()

            return response.json()

        except requests.RequestException as e:

            return {

                "success": False,

                "error": str(e),

            }
    def delete(

        self,

        endpoint,

    ):

        try:

            response = requests.delete(

                f"{self.base_url}{endpoint}",

                timeout=self.timeout,

            )

            response.raise_for_status()

            return response.json()

        except requests.RequestException as e:

            return {

                "success": False,

                "error": str(e),

            }


    def health(

        self,

    ):

        return self.get(

            "/health"

        )


    def get_contracts(

        self,

    ):

        return self.get(

            "/api/contracts"

        )


    def get_contract(

        self,

        contract_id,

    ):
        
        result = self.get(f"/api/contracts/{contract_id}")

        if result.get("error"):
            return {
                "success": False,
                "error": result["error"],
            }
        return {
            "success": True,
             "contract": result,
        }

    def get_analytics(

        self,

    ):

        return self.get(

            "/api/analytics"

        )


    def get_audits(

        self,

    ):

        return self.get(

            "/api/audit"

        )


    def get_approvals(

        self,

    ):

        return self.get(

            "/api/approvals"

        )


    def get_exceptions(

        self,

    ):

        return self.get(

            "/api/exceptions"

        )


    def get_agent_traces(

        self,

    ):

        return self.get(

            "/api/traces"

        )
    def upload_contract(

        self,

        file_path,

    ):

        try:

            with open(

                file_path,

                "rb",

            ) as file:

                files = {

                    "file": (

                        file_path.split("/")[-1],

                        file,

                        "application/pdf",

                    )

                }

                return self.post(

                    "/api/upload",

                    files=files,

                )

        except Exception as e:

            return {

                "success": False,

                "error": str(e),

            }


    def run_pipeline(

        self,

        contract_id,

    ):

        return self.post(

            f"/api/agent/run/{contract_id}"

        )


    def agent_health(

        self,

    ):

        return self.get(

            "/api/agent/health"

        )


    def analytics_dashboard(

        self,

    ):

        return self.get(

            "/api/analytics"

        )


if __name__ == "__main__":

    api = APIClient()

    print("=" * 60)

    print("API CLIENT TEST")

    print("=" * 60)

    print()

    print("Health")

    print(

        api.health()

    )

    print()

    print("Analytics")

    print(

        api.get_analytics()

    )

    print()

    print("Contracts")

    print(

        api.get_contracts()

    )

    print()

    print("Approvals")

    print(

        api.get_approvals()

    )

    print()

    print("Agent Health")

    print(

        api.agent_health()

    )
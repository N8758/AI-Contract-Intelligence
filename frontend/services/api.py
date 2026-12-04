import requests
from pathlib import Path
import mimetypes

from frontend.services.auth_service import SupabaseAuthService
from frontend.services.auth_service import SupabaseAuthError
from frontend.utils.config import API_BASE_URL, setting

API_BASE_URL = API_BASE_URL


class APIClient:

    def __init__(self):

        self.base_url = API_BASE_URL

        self.timeout = 60

    def _headers(self):
        headers = {}
        access_token = SupabaseAuthService().access_token()
        organization_id = setting("SUPABASE_ORGANIZATION_ID")
        if access_token:
            headers["Authorization"] = f"Bearer {access_token}"
        if organization_id:
            headers["X-Organization-ID"] = organization_id
        return headers

    @staticmethod
    def _error_response(error):
        response = getattr(error, "response", None)
        if response is not None:
            try:
                body = response.json()
                detail = body.get("detail") or body.get("error_description")
                if detail:
                    return {"success": False, "error": detail}
            except (ValueError, AttributeError):
                pass
        return {"success": False, "error": str(error)}

    def get(

        self,

        endpoint,

    ):

        try:

            response = requests.get(

                f"{self.base_url}{endpoint}",

                timeout=self.timeout,
                headers=self._headers(),

            )

            response.raise_for_status()

            return response.json()

        except (requests.RequestException, SupabaseAuthError) as e:
            return self._error_response(e)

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
                headers=self._headers(),

            )

            response.raise_for_status()

            return response.json()

        except (requests.RequestException, SupabaseAuthError) as e:
            return self._error_response(e)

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
                headers=self._headers(),

            )

            response.raise_for_status()

            return response.json()

        except (requests.RequestException, SupabaseAuthError) as e:
            return self._error_response(e)
    def delete(

        self,

        endpoint,

    ):

        try:

            response = requests.delete(

                f"{self.base_url}{endpoint}",

                timeout=self.timeout,
                headers=self._headers(),

            )

            response.raise_for_status()

            return response.json()

        except (requests.RequestException, SupabaseAuthError) as e:
            return self._error_response(e)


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
        original_filename=None,

    ):

        try:

            with open(

                file_path,

                "rb",

            ) as file:

                files = {
                    "file": (
                        original_filename or Path(file_path).name,

                        file,

                        mimetypes.guess_type(original_filename or file_path)[0]
                        or "application/octet-stream",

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
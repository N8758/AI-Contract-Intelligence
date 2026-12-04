from frontend.services.api import APIClient


class UploadService:

    def __init__(self):

        self.api = APIClient()

    def upload_pdf(

        self,

        file_path,
        original_filename=None,

    ):

        return self.api.upload_contract(

            file_path,
            original_filename=original_filename,

        )

    def run_pipeline(

        self,

        contract_id,

    ):

        return self.api.run_pipeline(

            contract_id,

        )

    def upload_and_process(

        self,

        file_path,
        original_filename=None,

    ):

        upload_response = self.upload_pdf(

            file_path,
            original_filename=original_filename,

        )

        if not upload_response.get(

            "success",

            False,

        ):

            return upload_response

        contract_id = upload_response.get(

            "contract_id",

        )

        if not contract_id:

            return {

                "success": False,

                "error": "Contract ID not returned by upload API.",

            }

        pipeline_response = self.run_pipeline(

            contract_id,

        )

        return {

            "success": True,

            "upload": upload_response,

            "pipeline": pipeline_response,

        }
    def get_contract(

        self,

        contract_id,

    ):

        return self.api.get_contract(

            contract_id,

        )


    def get_contracts(

        self,

    ):

        return self.api.get_contracts()


    def delete_contract(

        self,

        contract_id,

    ):

        return self.api.delete(

            f"/api/contracts/{contract_id}"

        )


    def health(

        self,

    ):

        return self.api.health()


    def analytics(

        self,

    ):

        return self.api.get_analytics()


    def agent_health(

        self,

    ):

        return self.api.agent_health()


    def replay(

        self,

        contract_id,

    ):

        return self.api.get(

            f"/api/agent/replay/{contract_id}"

        )
    def system_status(

        self,

    ):

        return {

            "backend": self.health(),

            "agent": self.agent_health(),

            "analytics": self.analytics(),

        }


if __name__ == "__main__":

    service = UploadService()

    print("=" * 60)

    print("UPLOAD SERVICE TEST")

    print("=" * 60)

    print()

    print("Backend Health")

    print(

        service.health()

    )

    print()

    print("Agent Health")

    print(

        service.agent_health()

    )

    print()

    print("Analytics")

    print(

        service.analytics()

    )

    print()

    print("Contracts")

    print(

        service.get_contracts()

    )

    print()

    sample_pdf = "sample.pdf"

    import os

    if os.path.exists(sample_pdf):

        print("=" * 60)

        print("UPLOADING SAMPLE PDF")

        print("=" * 60)

        result = service.upload_and_process(

            sample_pdf,

        )

        print(result)

    else:

        print(

            f"Sample file '{sample_pdf}' not found. "

            "Skipping upload test."

        )

    print()

    print("=" * 60)

    print("SYSTEM STATUS")

    print("=" * 60)

    print(

        service.system_status()

    )
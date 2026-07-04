from frontend.services.api import APIClient


class ContractService:

    def __init__(self):

        self.api = APIClient()

    def get_all_contracts(

        self,

    ):

        return self.api.get_contracts()

    def get_contract(

        self,

        contract_id,

    ):

        return self.api.get_contract(

            contract_id,

        )

    def create_contract(

        self,

        data,

    ):

        return self.api.post(

            "/api/contracts",

            json=data,

        )

    def update_contract(

        self,

        contract_id,

        data,

    ):

        return self.api.put(

            f"/api/contracts/{contract_id}",

            json=data,

        )
    def delete_contract(

        self,

        contract_id,

    ):

        return self.api.delete(

            f"/api/contracts/{contract_id}"

        )


    def search_contracts(

        self,

        keyword,

    ):

        contracts = self.get_all_contracts()

        if not contracts.get(

            "success",

            False,

        ):

            return contracts

        data = contracts.get(

            "contracts",

            [],

        )

        keyword = keyword.lower()

        results = [

            contract

            for contract in data

            if keyword in str(

                contract.get(

                    "contract_title",

                    "",

                )

            ).lower()

            or keyword in str(

                contract.get(

                    "vendor_name",

                    "",

                )

            ).lower()

            or keyword in str(

                contract.get(

                    "contract_number",

                    "",

                )

            ).lower()

        ]

        return {

            "success": True,

            "contracts": results,

        }


    def get_pending_contracts(

        self,

    ):

        return self.api.get(

            "/api/contracts/pending"

        )


    def get_approved_contracts(

        self,

    ):

        return self.api.get(

            "/api/contracts/approved"

        )


    def get_analytics(

        self,

    ):

        return self.api.get_analytics()


    def health(

        self,

    ):

        return self.api.health()
    def system_summary(

        self,

    ):

        return {

            "health": self.health(),

            "analytics": self.get_analytics(),

            "contracts": self.get_all_contracts(),

        }


if __name__ == "__main__":

    service = ContractService()

    print("=" * 60)

    print("CONTRACT SERVICE TEST")

    print("=" * 60)

    print()

    print("Backend Health")

    print(

        service.health()

    )

    print()

    print("Analytics")

    print(

        service.get_analytics()

    )

    print()

    print("Contracts")

    contracts = service.get_all_contracts()

    print(

        contracts

    )

    print()

    if contracts.get(

        "success",

        False,

    ):

        contract_list = contracts.get(

            "contracts",

            [],

        )

        print(

            f"Total Contracts: {len(contract_list)}"

        )

        if contract_list:

            first_contract = contract_list[0]

            contract_id = first_contract.get("id")

            if contract_id:

                print()

                print("Contract Details")

                print(

                    service.get_contract(

                        contract_id,

                    )

                )

    print()

    print("=" * 60)

    print("SYSTEM SUMMARY")

    print("=" * 60)

    print(

        service.system_summary()

    )
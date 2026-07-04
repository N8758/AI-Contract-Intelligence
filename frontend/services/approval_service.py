from frontend.services.api import APIClient


class ApprovalService:

    def __init__(self):

        self.api = APIClient()

    def get_all_approvals(

        self,

    ):

        return self.api.get(

            "/api/approvals"

        )

    def get_approval(

        self,

        approval_id,

    ):

        return self.api.get(

            f"/api/approvals/{approval_id}"

        )

    def approve_contract(

        self,

        contract_id,

        reviewer_id,

        comments="",

    ):

        payload = {

            "reviewer_id": reviewer_id,

            "decision": "APPROVED",

            "comments": comments,

        }

        return self.api.post(

            f"/api/approvals/{contract_id}/approve",

            json=payload,

        )

    def reject_contract(

        self,

        contract_id,

        reviewer_id,

        comments,

    ):

        payload = {

            "reviewer_id": reviewer_id,

            "decision": "REJECTED",

            "comments": comments,

        }

        return self.api.post(

            f"/api/approvals/{contract_id}/reject",

            json=payload,

        )
    def get_pending_approvals(

        self,

    ):

        return self.api.get(

            "/api/approvals/pending"

        )


    def get_approved_approvals(

        self,

    ):

        return self.api.get(

            "/api/approvals/approved"

        )


    def get_rejected_approvals(

        self,

    ):

        return self.api.get(

            "/api/approvals/rejected"

        )


    def delete_approval(

        self,

        approval_id,

    ):

        return self.api.delete(

            f"/api/approvals/{approval_id}"

        )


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
    def summary(

        self,

    ):

        return {

            "health": self.health(),

            "analytics": self.analytics(),

            "contracts": self.get_contracts(),

            "approvals": self.get_all_approvals(),

            "agent": self.agent_health(),

        }


    def system_status(

        self,

    ):

        return {

            "backend": self.health(),

            "agent": self.agent_health(),

            "analytics": self.analytics(),

        }


if __name__ == "__main__":

    service = ApprovalService()

    print("=" * 60)

    print("APPROVAL SERVICE TEST")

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

    print("All Approvals")

    approvals = service.get_all_approvals()

    print(

        approvals

    )

    print()

    print("Contracts")

    print(

        service.get_contracts()

    )

    print()

    print("=" * 60)

    print("SYSTEM STATUS")

    print("=" * 60)

    print(

        service.system_status()

    )

    print()

    print("=" * 60)

    print("SUMMARY")

    print("=" * 60)

    print(

        service.summary()

    )
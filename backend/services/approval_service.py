from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from backend.database.session import SessionLocal
from backend.models.approval import Approval


class ApprovalService:

    def __init__(self):

        self.db: Session = SessionLocal()

    def get_all(self) -> List[Approval]:

        return (

            self.db.query(Approval)

            .order_by(Approval.created_at.desc())

            .all()

        )

    def get_by_id(

        self,

        approval_id: UUID,

    ) -> Optional[Approval]:

        return (

            self.db.query(Approval)

            .filter(

                Approval.id == approval_id

            )

            .first()

        )

    def create(

        self,

        approval: Approval,

    ) -> Approval:

        self.db.add(

            approval

        )

        self.db.commit()

        self.db.refresh(

            approval

        )

        return approval

    def update(

        self,

        approval_id: UUID,

        data: dict,

    ) -> Optional[Approval]:

        approval = self.get_by_id(

            approval_id

        )

        if approval is None:

            return None

        for key, value in data.items():

            if hasattr(

                approval,

                key,

            ):

                setattr(

                    approval,

                    key,

                    value,

                )

        self.db.commit()

        self.db.refresh(

            approval

        )

        return approval
    def delete(

        self,

        approval_id: UUID,

    ) -> bool:

        approval = self.get_by_id(

            approval_id,

        )

        if approval is None:

            return False

        self.db.delete(

            approval,

        )

        self.db.commit()

        return True


    def get_pending(

        self,

    ) -> List[Approval]:

        return (

            self.db.query(Approval)

            .filter(

                Approval.status == "Pending"

            )

            .all()

        )


    def get_approved(

        self,

    ) -> List[Approval]:

        return (

            self.db.query(Approval)

            .filter(

                Approval.status == "Approved"

            )

            .all()

        )


    def get_rejected(

        self,

    ) -> List[Approval]:

        return (

            self.db.query(Approval)

            .filter(

                Approval.status == "Rejected"

            )

            .all()

        )


    def get_by_contract(

        self,

        contract_id: UUID,

    ) -> List[Approval]:

        return (

            self.db.query(Approval)

            .filter(

                Approval.contract_id == contract_id

            )

            .order_by(

                Approval.created_at.desc()

            )

            .all()

        )


    def get_by_reviewer(

        self,

        reviewer_id: UUID,

    ) -> List[Approval]:

        return (

            self.db.query(Approval)

            .filter(

                Approval.reviewer_id == reviewer_id

            )

            .order_by(

                Approval.created_at.desc()

            )

            .all()

        )
    def count(

        self,

    ) -> int:

        return self.db.query(

            Approval

        ).count()


    def count_pending(

        self,

    ) -> int:

        return (

            self.db.query(Approval)

            .filter(

                Approval.status == "Pending"

            )

            .count()

        )


    def count_approved(

        self,

    ) -> int:

        return (

            self.db.query(Approval)

            .filter(

                Approval.status == "Approved"

            )

            .count()

        )


    def count_rejected(

        self,

    ) -> int:

        return (

            self.db.query(Approval)

            .filter(

                Approval.status == "Rejected"

            )

            .count()

        )


    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    service = ApprovalService()

    print("=" * 60)

    print("APPROVAL SERVICE TEST")

    print("=" * 60)

    print(

        "Total Approvals :",

        service.count(),

    )

    print(

        "Pending :",

        service.count_pending(),

    )

    print(

        "Approved :",

        service.count_approved(),

    )

    print(

        "Rejected :",

        service.count_rejected(),

    )

    service.close()
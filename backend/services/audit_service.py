from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from backend.database.session import SessionLocal
from backend.models.audit import Audit


class AuditService:

    def __init__(self):

        self.db: Session = SessionLocal()

    def get_all(self) -> List[Audit]:

        return (

            self.db.query(Audit)

            .order_by(Audit.created_at.desc())

            .all()

        )

    def get_by_id(

        self,

        audit_id: UUID,

    ) -> Optional[Audit]:

        return (

            self.db.query(Audit)

            .filter(

                Audit.id == audit_id

            )

            .first()

        )

    def create(

        self,

        audit: Audit,

    ) -> Audit:

        self.db.add(

            audit

        )

        self.db.commit()

        self.db.refresh(

            audit

        )

        return audit

    def update(

        self,

        audit_id: UUID,

        data: dict,

    ) -> Optional[Audit]:

        audit = self.get_by_id(

            audit_id

        )

        if audit is None:

            return None

        for key, value in data.items():

            if hasattr(

                audit,

                key,

            ):

                setattr(

                    audit,

                    key,

                    value,

                )

        self.db.commit()

        self.db.refresh(

            audit

        )

        return audit
    def delete(

        self,

        audit_id: UUID,

    ) -> bool:

        audit = self.get_by_id(

            audit_id,

        )

        if audit is None:

            return False

        self.db.delete(

            audit,

        )

        self.db.commit()

        return True


    def get_by_contract(

        self,

        contract_id: UUID,

    ) -> List[Audit]:

        return (

            self.db.query(Audit)

            .filter(

                Audit.contract_id == contract_id

            )

            .order_by(

                Audit.created_at.desc()

            )

            .all()

        )


    def get_by_agent(

        self,

        agent_name: str,

    ) -> List[Audit]:

        return (

            self.db.query(Audit)

            .filter(

                Audit.agent_name == agent_name

            )

            .order_by(

                Audit.created_at.desc()

            )

            .all()

        )


    def get_by_status(

        self,

        status: str,

    ) -> List[Audit]:

        return (

            self.db.query(Audit)

            .filter(

                Audit.status == status

            )

            .order_by(

                Audit.created_at.desc()

            )

            .all()

        )


    def get_failed_logs(

        self,

    ) -> List[Audit]:

        return (

            self.db.query(Audit)

            .filter(

                Audit.status == "FAILED"

            )

            .order_by(

                Audit.created_at.desc()

            )

            .all()

        )


    def get_success_logs(

        self,

    ) -> List[Audit]:

        return (

            self.db.query(Audit)

            .filter(

                Audit.status == "SUCCESS"

            )

            .order_by(

                Audit.created_at.desc()

            )

            .all()

        )
    def count(

        self,

    ) -> int:

        return self.db.query(

            Audit

        ).count()


    def count_failed(

        self,

    ) -> int:

        return (

            self.db.query(Audit)

            .filter(

                Audit.status == "FAILED"

            )

            .count()

        )


    def count_success(

        self,

    ) -> int:

        return (

            self.db.query(Audit)

            .filter(

                Audit.status == "SUCCESS"

            )

            .count()

        )


    def count_by_agent(

        self,

        agent_name: str,

    ) -> int:

        return (

            self.db.query(Audit)

            .filter(

                Audit.agent_name == agent_name

            )

            .count()

        )


    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    service = AuditService()

    print("=" * 60)

    print("AUDIT SERVICE TEST")

    print("=" * 60)

    print(

        "Total Audit Logs :",

        service.count(),

    )

    print(

        "Successful Logs :",

        service.count_success(),

    )

    print(

        "Failed Logs :",

        service.count_failed(),

    )

    print(

        "Worker Agent Logs :",

        service.count_by_agent(

            "Worker Agent",

        ),

    )

    service.close()
from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from backend.database.session import SessionLocal
from backend.models.exception import ExceptionRecord


class ExceptionService:

    def __init__(self):

        self.db: Session = SessionLocal()

    def get_all(self) -> List[ExceptionRecord]:

        return (

            self.db.query(ExceptionRecord)

            .order_by(ExceptionRecord.created_at.desc())

            .all()

        )

    def get_by_id(

        self,

        exception_id: UUID,

    ) -> Optional[ExceptionRecord]:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.id == exception_id

            )

            .first()

        )

    def create(

        self,

        exception: ExceptionRecord,

    ) -> ExceptionRecord:

        self.db.add(

            exception

        )

        self.db.commit()

        self.db.refresh(

            exception

        )

        return exception

    def update(

        self,

        exception_id: UUID,

        data: dict,

    ) -> Optional[ExceptionRecord]:

        exception = self.get_by_id(

            exception_id

        )

        if exception is None:

            return None

        for key, value in data.items():

            if hasattr(exception, key):

                setattr(

                    exception,

                    key,

                    value,

                )

        self.db.commit()

        self.db.refresh(

            exception

        )

        return exception
    def delete(

        self,

        exception_id: UUID,

    ) -> bool:

        exception = self.get_by_id(

            exception_id,

        )

        if exception is None:

            return False

        self.db.delete(

            exception,

        )

        self.db.commit()

        return True


    def get_open_exceptions(

        self,

    ) -> List[ExceptionRecord]:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.status == "OPEN"

            )

            .order_by(

                ExceptionRecord.created_at.desc()

            )

            .all()

        )


    def get_resolved_exceptions(

        self,

    ) -> List[ExceptionRecord]:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.status == "RESOLVED"

            )

            .order_by(

                ExceptionRecord.created_at.desc()

            )

            .all()

        )


    def get_by_contract(

        self,

        contract_id: UUID,

    ) -> List[ExceptionRecord]:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.contract_id == contract_id

            )

            .order_by(

                ExceptionRecord.created_at.desc()

            )

            .all()

        )


    def get_by_severity(

        self,

        severity: str,

    ) -> List[ExceptionRecord]:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.severity == severity

            )

            .order_by(

                ExceptionRecord.created_at.desc()

            )

            .all()

        )


    def get_by_status(

        self,

        status: str,

    ) -> List[ExceptionRecord]:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.status == status

            )

            .order_by(

                ExceptionRecord.created_at.desc()

            )

            .all()

        )


    def mark_resolved(

        self,

        exception_id: UUID,

        resolved_by: str,

        resolution: str,

    ) -> Optional[ExceptionRecord]:

        exception = self.get_by_id(

            exception_id,

        )

        if exception is None:

            return None

        exception.status = "RESOLVED"

        exception.is_resolved = True

        exception.resolved_by = resolved_by

        exception.resolution = resolution

        self.db.commit()

        self.db.refresh(

            exception,

        )

        return exception
    def count(

        self,

    ) -> int:

        return self.db.query(

            ExceptionRecord

        ).count()


    def count_open(

        self,

    ) -> int:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.status == "OPEN"

            )

            .count()

        )


    def count_resolved(

        self,

    ) -> int:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.status == "RESOLVED"

            )

            .count()

        )


    def count_by_severity(

        self,

        severity: str,

    ) -> int:

        return (

            self.db.query(ExceptionRecord)

            .filter(

                ExceptionRecord.severity == severity

            )

            .count()

        )


    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    service = ExceptionService()

    print("=" * 60)

    print("EXCEPTION SERVICE TEST")

    print("=" * 60)

    print(

        "Total Exceptions :",

        service.count(),

    )

    print(

        "Open Exceptions :",

        service.count_open(),

    )

    print(

        "Resolved Exceptions :",

        service.count_resolved(),

    )

    print(

        "High Severity Exceptions :",

        service.count_by_severity(

            "HIGH",

        ),

    )

    print()

    print(

        "Open Exception Records"

    )

    print(

        service.get_open_exceptions()

    )

    service.close()
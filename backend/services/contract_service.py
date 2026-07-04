from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from backend.database.session import SessionLocal
from backend.models.contract import Contract


class ContractService:

    def __init__(self):

        self.db: Session = SessionLocal()

    def get_all(self) -> List[Contract]:

        return (

            self.db.query(Contract)

            .order_by(Contract.created_at.desc())

            .all()

        )

    def get_by_id(

        self,

        contract_id: UUID,

    ) -> Optional[Contract]:

        return (

            self.db.query(Contract)

            .filter(Contract.id == contract_id)

            .first()

        )

    def create(

        self,

        contract: Contract,

    ) -> Contract:

        self.db.add(contract)

        self.db.commit()

        self.db.refresh(contract)

        return contract

    def update(

        self,

        contract_id: UUID,

        data: dict,

    ) -> Optional[Contract]:

        contract = self.get_by_id(contract_id)

        if contract is None:

            return None

        for key, value in data.items():

            if hasattr(contract, key):

                setattr(contract, key, value)

        self.db.commit()

        self.db.refresh(contract)

        return contract
    def delete(

        self,

        contract_id: UUID,

    ) -> bool:

        contract = self.get_by_id(

            contract_id,

        )

        if contract is None:

            return False

        self.db.delete(contract)

        self.db.commit()

        return True


    def search_by_vendor(

        self,

        vendor_name: str,

    ) -> List[Contract]:

        return (

            self.db.query(Contract)

            .filter(

                Contract.vendor_name.ilike(

                    f"%{vendor_name}%"

                )

            )

            .all()

        )


    def search_by_status(

        self,

        status: str,

    ) -> List[Contract]:

        return (

            self.db.query(Contract)

            .filter(

                Contract.status == status

            )

            .all()

        )


    def search_by_contract_number(

        self,

        contract_number: str,

    ) -> Optional[Contract]:

        return (

            self.db.query(Contract)

            .filter(

                Contract.contract_number == contract_number

            )

            .first()

        )


    def get_pending_contracts(

        self,

    ) -> List[Contract]:

        return (

            self.db.query(Contract)

            .filter(

                Contract.approval_status == "PENDING"

            )

            .all()

        )


    def get_approved_contracts(

        self,

    ) -> List[Contract]:

        return (

            self.db.query(Contract)

            .filter(

                Contract.approval_status == "APPROVED"

            )

            .all()

        )
    
    def get_rejected_contracts(

        self,

    ) -> List[Contract]:

        return (

            self.db.query(Contract)

            .filter(

                Contract.approval_status == "REJECTED"

            )

            .all()

        )


    def count_contracts(

        self,

    ) -> int:

        return self.db.query(Contract).count()


    def get_average_confidence(

        self,

    ) -> float:

        contracts = self.db.query(Contract).all()

        if not contracts:

            return 0.0

        total = sum(

            contract.confidence_score or 0

            for contract in contracts

        )

        return round(

            total / len(contracts),

            2,

        )


    def close(

        self,

    ):

        self.db.close()


if __name__ == "__main__":

    service = ContractService()

    print("=" * 60)

    print("CONTRACT SERVICE TEST")

    print("=" * 60)

    print(

        "Total Contracts :",

        service.count_contracts(),

    )

    print(

        "Average Confidence :",

        service.get_average_confidence(),

    )

    print(

        "Pending Contracts :",

        len(service.get_pending_contracts()),

    )

    print(

        "Approved Contracts :",

        len(service.get_approved_contracts()),

    )

    print(

        "Rejected Contracts :",

        len(service.get_rejected_contracts()),

    )

    service.close()
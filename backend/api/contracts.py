from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.contract import Contract
from backend.schemas.contract_schema import (
    ContractCreate,
    ContractUpdate,
    ContractResponse,
)
from backend.middleware.auth import get_organization_context

router = APIRouter()

@router.post('/', response_model=ContractResponse, status_code=status.HTTP_201_CREATED)
def create_contract(
    payload: ContractCreate,
    db: Session = Depends(get_db),
    organization_context=Depends(get_organization_context),
):
    user_id, organization_id = organization_context
    exists = db.query(Contract).filter(
        Contract.organization_id == organization_id,
        Contract.contract_number == payload.contract_number,
    ).first()
    if exists:
        raise HTTPException(status_code=400, detail='Contract number already exists.')
    contract = Contract(**payload.model_dump(exclude={"organization_id"}))
    contract.organization_id = organization_id
    contract.owner_id = user_id
    contract.created_by = user_id
    contract.updated_by = user_id
    db.add(contract)
    db.commit()
    db.refresh(contract)
    return contract

@router.get('/', response_model=List[ContractResponse])
def get_contracts(
    db: Session = Depends(get_db),
    organization_context=Depends(get_organization_context),
):
    _, organization_id = organization_context
    return db.query(Contract).filter(
        Contract.organization_id == organization_id
    ).order_by(Contract.created_at.desc()).all()

@router.get('/{contract_id}', response_model=ContractResponse)
def get_contract(
    contract_id: UUID,
    db: Session = Depends(get_db),
    organization_context=Depends(get_organization_context),
):
    _, organization_id = organization_context
    contract = db.query(Contract).filter(
        Contract.id == contract_id,
        Contract.organization_id == organization_id,
    ).first()
    if not contract:
        raise HTTPException(status_code=404, detail='Contract not found.')
    return contract

@router.put('/{contract_id}', response_model=ContractResponse)
def update_contract(
    contract_id: UUID,
    payload: ContractUpdate,
    db: Session = Depends(get_db),
    organization_context=Depends(get_organization_context),
):
    user_id, organization_id = organization_context
    contract = db.query(Contract).filter(
        Contract.id == contract_id,
        Contract.organization_id == organization_id,
    ).first()
    if not contract:
        raise HTTPException(status_code=404, detail='Contract not found.')
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(contract, key, value)
    contract.updated_by = user_id
    db.commit()
    db.refresh(contract)
    return contract

@router.delete('/{contract_id}')
def delete_contract(
    contract_id: UUID,
    db: Session = Depends(get_db),
    organization_context=Depends(get_organization_context),
):
    _, organization_id = organization_context
    contract = db.query(Contract).filter(
        Contract.id == contract_id,
        Contract.organization_id == organization_id,
    ).first()
    if not contract:
        raise HTTPException(status_code=404, detail='Contract not found.')
    db.delete(contract)
    db.commit()
    return {'success': True, 'message': 'Contract deleted successfully.'}


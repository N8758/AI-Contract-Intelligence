from fastapi import APIRouter, HTTPException

from backend.agents.intake_agent import IntakeAgent
from backend.agents.worker_agent import WorkerAgent
from backend.agents.verifier_agent import VerifierAgent
from backend.agents.approval_agent import ApprovalAgent
from backend.agents.replay_agent import ReplayAgent
from backend.database.session import SessionLocal
from backend.models.contract import Contract
from backend.agents.exception_agent import ExceptionAgent

router = APIRouter()

db = SessionLocal()

intake_agent = IntakeAgent()
worker_agent = WorkerAgent()
verifier_agent = VerifierAgent()
approval_agent = ApprovalAgent()
replay_agent = ReplayAgent()
exception_agent = ExceptionAgent()


@router.post("/run/{contract_id}")
def run_agent_pipeline(contract_id: str):

    contract = db.query(Contract).filter(
        Contract.id == contract_id
    ).first()

    if contract is None:

        raise HTTPException(
            status_code=404,
            detail="Contract not found."
        )

    worker_result = worker_agent.process(contract)

    db.refresh(contract)

    print("AFTER WORKER")
    print(contract.vendor_name)
    print(contract.review_status)
    print(contract.worker_output)



    print("=" * 60)
    print("WORKER RESULT")
    print(worker_result)
    print("=" * 60)


    if not worker_result["success"]:
        exception_agent.handle(
        contract_id=contract.id,
        reason="WORKER_FAILED",
        details=worker_result["error"],
        severity="HIGH",
    )

        return worker_result

    verifier_result = verifier_agent.verify(

        worker_result["contract"],

        worker_result,

    )

    if not verifier_result["success"]:

        return verifier_result
    
    contract = db.query(Contract).filter(
    Contract.id == contract_id
).first()

    approval_result = approval_agent.approve(

        contract,

        verifier_result,

    )

    if not approval_result["success"]:

        return approval_result

    replay_result = replay_agent.replay(

        verifier_result["contract"].id,


    )

    exception_agent.handle(
    contract_id=contract.id,
    reason="TEST_EXCEPTION",
    details="Testing Exception Queue",
    severity="HIGH",
)

    return {

        "success": True,

        "worker": worker_result,

        "verifier": verifier_result,

        "approval": approval_result,

        "replay": replay_result,

    }
@router.post("/worker/{contract_id}")
def run_worker(contract_id: str):

    contract = db.query(Contract).filter(
        Contract.id == contract_id
    ).first()

    if contract is None:

        raise HTTPException(
            status_code=404,
            detail="Contract not found."
        )

    return worker_agent.process(contract)


@router.post("/verifier/{contract_id}")
def run_verifier(contract_id: str):

    contract = db.query(Contract).filter(
        Contract.id == contract_id
    ).first()

    if contract is None:

        raise HTTPException(
            status_code=404,
            detail="Contract not found."
        )

    worker_result = worker_agent.process(contract)

    db.refresh(contract)

    print("AFTER WORKER")
    print(contract.vendor_name)
    print(contract.review_status)
    print(contract.worker_output)

    if not worker_result["success"]:
        exception_agent.handle(
        contract_id=contract.id,
        reason="VERIFIER_FAILED",
        details=verifier_result["error"],
        severity="HIGH",
    )
        print("=" * 60)
        print("VERIFIER RESULT")
        print(verifier_result)
        print("=" * 60)

        return worker_result

    return verifier_agent.verify(

        contract,

        worker_result,

    )


@router.post("/approval/{contract_id}")
def run_approval(contract_id: str):

    contract = db.query(Contract).filter(
        Contract.id == contract_id
    ).first()

    if contract is None:

        raise HTTPException(
            status_code=404,
            detail="Contract not found."
        )

    worker_result = worker_agent.process(contract)

    db.refresh(contract)

    print("AFTER WORKER")
    print(contract.vendor_name)
    print(contract.review_status)
    print(contract.worker_output)

    if not worker_result["success"]:

        exception_agent.handle(
        contract_id=contract.id,
        reason="APPROVAL_FAILED",
        details=approval_result["error"],
        severity="HIGH",
    )
        

        print("=" * 60)
        print("APPROVAL RESULT")
        print(approval_result)
        print("=" * 60)

        return worker_result

    verifier_result = verifier_agent.verify(

        worker_result["contract"],

        worker_result,

    )

    if not verifier_result["success"]:

        return verifier_result

    return approval_agent.approve(

        contract,

        verifier_result,

    )
@router.get("/replay/{contract_id}")
def run_replay(contract_id: str):

    contract = db.query(Contract).filter(
        Contract.id == contract_id
    ).first()

    if contract is None:

        raise HTTPException(
            status_code=404,
            detail="Contract not found."
        )

    return replay_agent.replay(
        contract.id
    )


@router.get("/health")
def agent_health():

    return {

        "success": True,

        "status": "Healthy",

        "agents": {

            "intake": "READY",

            "worker": "READY",

            "verifier": "READY",

            "approval": "READY",

            "replay": "READY",

        }

    }


@router.get("/agents")
def list_agents():

    return {

        "success": True,

        "agents": [

            {

                "name": "Intake Agent",

                "role": "Document Intake"

            },

            {

                "name": "Worker Agent",

                "role": "AI Contract Analysis"

            },

            {

                "name": "Verifier Agent",

                "role": "AI Verification"

            },

            {

                "name": "Approval Agent",

                "role": "Approval Workflow"

            },

            {

                "name": "Replay Agent",

                "role": "Audit Replay"

            }

        ]

    }


@router.on_event("shutdown")
def shutdown_agents():

    intake_agent.close()

    worker_agent.close()

    verifier_agent.close()

    approval_agent.close()

    replay_agent.close()
    exception_agent.close()

    db.close()
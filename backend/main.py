from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database.database import Base, engine

from backend.models.contract import Contract
from backend.models.user import User
from backend.models.approval import Approval
from backend.models.audit import Audit
from backend.models.exception import ExceptionRecord
from backend.models.trace import AgentTrace

from backend.api.upload import router as upload_router
from backend.api.contracts import router as contracts_router
from backend.api.approvals import router as approvals_router
from backend.api.audit import router as audit_router
from backend.api.analytics import router as analytics_router
from backend.api.agent import router as agent_router
from backend.api.traces import router as traces_router
from backend.api.exceptions import router as exceptions_router

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Enterprise Contract Intelligence Platform",
    description="Multi-Agent AI Contract Intelligence System",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(
    upload_router,
    prefix="/api/upload",
    tags=["Upload"],
)

app.include_router(
    contracts_router,
    prefix="/api/contracts",
    tags=["Contracts"],
)

app.include_router(
    approvals_router,
    prefix="/api/approvals",
    tags=["Approvals"],
)

app.include_router(
    audit_router,
    prefix="/api/audit",
    tags=["Audit"],
)

app.include_router(
    analytics_router,
    prefix="/api/analytics",
    tags=["Analytics"],
)

app.include_router(
    agent_router,
    prefix="/api/agent",
    tags=["Agent"],
)

app.include_router(
    traces_router,
    prefix="/api/traces",
    tags=["Agent Traces"],
)

app.include_router(
    exceptions_router,
    prefix="/api/exceptions",
    tags=["Exceptions"],
)



@app.get("/")
def root():

    return {

        "success": True,

        "application": "AI Enterprise Contract Intelligence Platform",

        "version": "1.0.0",

        "status": "Running",

        "documentation": "/docs",

    }


@app.get("/health")
def health():

    return {

        "success": True,

        "status": "Healthy",

        "database": "Connected",

        "api": "Running",

    }


@app.get("/info")
def info():

    return {

        "project": "AI Enterprise Contract Intelligence Platform",

        "ai_provider": "Groq",

        "database": "PostgreSQL",

        "framework": "FastAPI",

        "workflow": [

            "Upload",

            "Intake Agent",

            "Worker Agent",

            "Verifier Agent",

            "Approval Agent",

            "Replay Agent",

        ],

    }
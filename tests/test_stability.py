from pathlib import Path
from uuid import uuid4

import fitz
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.database.database import Base
from backend.database.session import get_db
from backend.api.upload import router as upload_router
from backend.middleware.auth import get_organization_context
from backend.models.organization import Organization
from backend.models.organization_member import OrganizationMember
from backend.models.user import User
from backend.llm.router import LLMRouter
from backend.models.contract import Contract
from backend.middleware import auth as auth_module


@pytest.fixture
def db_session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def upload_app(db_session):
    app = FastAPI()
    app.include_router(upload_router, prefix="/api/upload")

    def override_db():
        try:
            yield db_session
        finally:
            db_session.rollback()

    app.dependency_overrides[get_db] = override_db
    yield app


def test_upload_rejects_missing_organization_context(upload_app):
    client = TestClient(upload_app)
    response = client.post(
        "/api/upload/",
        files={"file": ("contract.pdf", b"%PDF-1.4\ntest", "application/pdf")},
    )
    assert response.status_code == 401


def test_upload_rejects_invalid_supabase_token(upload_app, monkeypatch):
    class Response:
        status_code = 401

    monkeypatch.setenv("SUPABASE_URL", "https://example.supabase.co")
    monkeypatch.setenv("SUPABASE_ANON_KEY", "public-test-key")
    monkeypatch.setattr(auth_module.requests, "get", lambda *args, **kwargs: Response())
    client = TestClient(upload_app)
    response = client.post(
        "/api/upload/",
        headers={"Authorization": "Bearer expired-or-invalid"},
        files={"file": ("contract.pdf", b"%PDF-1.4\ntest", "application/pdf")},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or expired authentication."


def test_authenticated_user_can_upload_pdf(
    upload_app, db_session, tmp_path, monkeypatch
):
    user_id = uuid4()
    organization_id = uuid4()
    user = User(
        id=user_id,
        full_name="Test User",
        email="test@example.com",
        password="not-used-by-auth",
    )
    organization = Organization(id=organization_id, name="Test Org", slug="test-org")
    db_session.add_all([user, organization])
    db_session.flush()
    db_session.add(
        OrganizationMember(
            user_id=user_id,
            organization_id=organization_id,
            role="reviewer",
            status="active",
        )
    )
    db_session.commit()
    monkeypatch.setenv("SUPABASE_URL", "https://example.supabase.co")
    monkeypatch.setenv("SUPABASE_ANON_KEY", "public-test-key")
    monkeypatch.setattr(
        auth_module.requests,
        "get",
        lambda *args, **kwargs: type(
            "Response",
            (),
            {
                "status_code": 200,
                "json": lambda self: {"id": str(user_id)},
            },
        )(),
    )
    monkeypatch.setattr("backend.api.upload.UPLOAD_DIR", tmp_path)

    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 72), "Agreement between Vendor A and Customer B.")
    pdf_content = document.tobytes()
    document.close()

    client = TestClient(upload_app)
    response = client.post(
        "/api/upload/",
        headers={"Authorization": "Bearer valid-test-token"},
        files={"file": ("contract.pdf", pdf_content, "application/pdf")},
    )
    assert response.status_code == 201, response.text
    contract = db_session.query(Contract).one()
    assert contract.organization_id == organization_id
    assert contract.created_by == user_id


def test_upload_rejects_invalid_pdf_content(upload_app):
    upload_app.dependency_overrides[get_organization_context] = lambda: (uuid4(), uuid4())
    client = TestClient(upload_app)
    response = client.post(
        "/api/upload/",
        files={"file": ("contract.pdf", b"not a pdf", "application/pdf")},
    )
    assert response.status_code == 400


def test_frontend_upload_sends_session_access_token(tmp_path, monkeypatch):
    from frontend.services.api import APIClient
    from frontend.services.auth_service import SupabaseAuthService

    source = tmp_path / "contract with spaces.pdf"
    source.write_bytes(b"sample")
    monkeypatch.setattr(
        SupabaseAuthService,
        "access_token",
        lambda self: "session-access-token",
    )

    captured = {}

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return {"success": True}

    def fake_post(url, **kwargs):
        captured["url"] = url
        captured["headers"] = kwargs["headers"]
        captured["filename"] = kwargs["files"]["file"][0]
        return Response()

    monkeypatch.setattr("frontend.services.api.requests.post", fake_post)
    result = APIClient().upload_contract(str(source))
    assert result["success"] is True
    assert captured["headers"]["Authorization"] == "Bearer session-access-token"
    assert captured["filename"] == source.name


def test_frontend_refreshes_expiring_supabase_session(monkeypatch):
    import time
    import streamlit as st

    from frontend.services.auth_service import AUTH_STATE_KEY, SupabaseAuthService

    st.session_state[AUTH_STATE_KEY] = {
        "access_token": "expired-access-token",
        "refresh_token": "refresh-token",
        "expires_at": int(time.time()) - 1,
        "user": {},
    }

    class Response:
        ok = True

        def json(self):
            return {
                "access_token": "refreshed-access-token",
                "refresh_token": "new-refresh-token",
                "expires_in": 3600,
            }

    monkeypatch.setattr(
        "frontend.services.auth_service.requests.post",
        lambda *args, **kwargs: Response(),
    )
    service = SupabaseAuthService()
    monkeypatch.setattr(service, "supabase_url", "https://example.supabase.co")
    monkeypatch.setattr(service, "anon_key", "public-test-key")

    assert service.access_token() == "refreshed-access-token"


def test_frontend_preserves_backend_auth_error_detail():
    import requests

    from frontend.services.api import APIClient

    response = type(
        "Response",
        (),
        {"json": lambda self: {"detail": "Invalid or expired authentication."}},
    )()
    error = requests.HTTPError("401 Client Error")
    error.response = response
    result = APIClient._error_response(error)
    assert result["error"] == "Invalid or expired authentication."


def test_real_pdf_extracts_text(tmp_path):
    from backend.parser.pdf_parser import PDFParser

    path = tmp_path / "contract.pdf"
    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 72), "This Agreement is between Example Vendor and Example Customer.")
    document.save(path)
    document.close()

    result = PDFParser().parse(str(path))
    assert result["success"] is True
    assert "Example Vendor" in result["content"]
    assert result["page_count"] == 1


def test_llm_router_falls_back(monkeypatch):
    router = LLMRouter()

    monkeypatch.setenv("LLM_FALLBACK_ENABLED", "true")
    router.fallback_enabled = True
    router.default_provider = "openai"
    router.fallback_provider = "groq"

    def fail(*args, **kwargs):
        raise RuntimeError("simulated provider failure")

    def succeed(*args, **kwargs):
        return {
            "success": True,
            "content": "fallback response",
            "model": "test-model",
            "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
            "finish_reason": "stop",
        }

    router.openai.generate = fail
    router.groq.generate = succeed
    result = router.generate("test")
    assert result["provider"] == "groq"
    assert result["content"] == "fallback response"

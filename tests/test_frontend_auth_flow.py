import time

import pytest
from streamlit.testing.v1 import AppTest

from frontend.services.auth_service import (
    AUTH_STATE_KEY,
    SupabaseAuthError,
    SupabaseAuthService,
)


def test_logged_out_app_only_renders_auth_page():
    app = AppTest.from_file("frontend/app.py").run(timeout=30)

    assert not app.exception
    assert [element.value for element in app.title] == ["Welcome"]
    assert all(element.value != "Contract workspace" for element in app.title)


def test_signed_in_app_lands_on_dashboard(monkeypatch):
    import frontend.services.api as api_module

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return [
                {
                    "contract_title": "Example contract",
                    "vendor_name": "Example vendor",
                    "approval_status": "PENDING",
                    "review_status": "pending",
                    "risk_level": "HIGH",
                    "created_at": "2026-01-01T00:00:00Z",
                }
            ]

    monkeypatch.setattr(api_module.requests, "get", lambda *args, **kwargs: Response())
    app = AppTest.from_file("frontend/app.py")
    app.session_state[AUTH_STATE_KEY] = {
        "access_token": "test-access-token",
        "refresh_token": "test-refresh-token",
        "expires_at": int(time.time()) + 3600,
        "user": {"email": "reviewer@example.test"},
    }

    app.run(timeout=30)
    assert not app.exception
    assert [element.value for element in app.title] == ["Contract workspace"]
    assert any("Example contract" in str(element.value) for element in app.dataframe)
    app.run(timeout=30)
    assert not app.exception
    assert [element.value for element in app.title] == ["Contract workspace"]


def test_supabase_sign_up_and_password_reset_use_auth_endpoints(monkeypatch):
    import frontend.services.auth_service as auth_module

    calls = []

    class Response:
        ok = True
        status_code = 200

        def json(self):
            return {"user": {"id": "test-user"}}

    monkeypatch.setattr(
        auth_module.requests,
        "post",
        lambda url, **kwargs: calls.append((url, kwargs["json"])) or Response(),
    )
    auth = SupabaseAuthService()
    monkeypatch.setattr(auth, "supabase_url", "https://example.supabase.co")
    monkeypatch.setattr(auth, "anon_key", "test-anon-key")

    assert auth.sign_up("Example User", "person@example.test", "long-enough-password") is False
    auth.request_password_reset("person@example.test")

    assert calls[0][0].endswith("/auth/v1/signup")
    assert calls[0][1]["data"]["full_name"] == "Example User"
    assert calls[1][0].endswith("/auth/v1/recover")


def test_invalid_supabase_credentials_return_auth_error(monkeypatch):
    import frontend.services.auth_service as auth_module

    class Response:
        ok = False
        status_code = 400

        def json(self):
            return {"msg": "Invalid login credentials"}

    monkeypatch.setattr(
        auth_module.requests,
        "post",
        lambda *args, **kwargs: Response(),
    )
    auth = SupabaseAuthService()
    monkeypatch.setattr(auth, "supabase_url", "https://example.supabase.co")
    monkeypatch.setattr(auth, "anon_key", "test-anon-key")

    with pytest.raises(SupabaseAuthError, match="Invalid login credentials"):
        auth.sign_in("person@example.test", "wrong-password")


def test_logout_clears_local_supabase_session(monkeypatch):
    import streamlit as st

    from frontend.services.auth_service import AUTH_STATE_KEY, SupabaseAuthService

    st.session_state[AUTH_STATE_KEY] = {
        "access_token": "temporary-access-token",
        "refresh_token": "temporary-refresh-token",
        "expires_at": int(time.time()) + 3600,
        "user": {},
    }
    calls = []

    class Response:
        status_code = 204

    monkeypatch.setattr(
        "frontend.services.auth_service.requests.post",
        lambda url, **kwargs: calls.append(url) or Response(),
    )
    auth = SupabaseAuthService()
    monkeypatch.setattr(auth, "supabase_url", "https://example.supabase.co")
    monkeypatch.setattr(auth, "anon_key", "test-anon-key")
    auth.sign_out()

    assert AUTH_STATE_KEY not in st.session_state
    assert calls == ["https://example.supabase.co/auth/v1/logout"]

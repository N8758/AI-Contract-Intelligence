import time

import requests
import streamlit as st

from frontend.utils.config import setting

AUTH_STATE_KEY = "supabase_auth_session"


class SupabaseAuthError(Exception):
    def __init__(self, message, invalid_token=False):
        super().__init__(message)
        self.invalid_token = invalid_token


class SupabaseAuthService:
    def __init__(self):
        self.supabase_url = setting("SUPABASE_URL")
        self.anon_key = setting("SUPABASE_ANON_KEY")
        self.timeout = 15

    @property
    def configured(self):
        return bool(self.supabase_url and self.anon_key)

    def _request(self, endpoint, payload):
        if not self.configured:
            raise SupabaseAuthError("Supabase authentication is not configured.")
        try:
            response = requests.post(
                f"{self.supabase_url.rstrip('/')}/auth/v1/{endpoint}",
                headers={"apikey": self.anon_key, "Content-Type": "application/json"},
                json=payload,
                timeout=self.timeout,
            )
        except requests.RequestException as exc:
            raise SupabaseAuthError("Unable to reach the authentication service.") from exc

        try:
            body = response.json()
        except ValueError:
            body = {}
        if not response.ok:
            message = body.get("msg") or body.get("message") or body.get("error_description")
            if response.status_code in (400, 401, 403):
                raise SupabaseAuthError(
                    message or "Email or password is invalid.",
                    invalid_token=True,
                )
            raise SupabaseAuthError("Authentication service returned an error.")
        return body

    def _save_session(self, body):
        if not body.get("access_token") or not body.get("refresh_token"):
            raise SupabaseAuthError("Authentication service returned an incomplete session.")
        expires_at = body.get("expires_at")
        if expires_at is None:
            expires_at = int(time.time()) + int(body.get("expires_in", 3600))
        st.session_state[AUTH_STATE_KEY] = {
            "access_token": body["access_token"],
            "refresh_token": body["refresh_token"],
            "expires_at": int(expires_at),
            "user": body.get("user", {}),
        }

    def sign_in(self, email, password):
        if not email.strip() or not password:
            raise SupabaseAuthError("Enter your Supabase account email and password.")
        body = self._request(
            "token?grant_type=password",
            {"email": email.strip(), "password": password},
        )
        self._save_session(body)

    def sign_up(self, full_name, email, password):
        body = self._request(
            "signup",
            {
                "email": email.strip(),
                "password": password,
                "data": {"full_name": full_name.strip()},
            },
        )
        if body.get("access_token") and body.get("refresh_token"):
            self._save_session(body)
            return True
        return False

    def request_password_reset(self, email):
        self._request("recover", {"email": email.strip()})

    def sign_out(self):
        session = st.session_state.pop(AUTH_STATE_KEY, None)
        if not session or not self.configured:
            return
        try:
            requests.post(
                f"{self.supabase_url.rstrip('/')}/auth/v1/logout",
                headers={
                    "apikey": self.anon_key,
                    "Authorization": f"Bearer {session['access_token']}",
                },
                timeout=self.timeout,
            )
        except requests.RequestException:
            pass

    def access_token(self):
        session = st.session_state.get(AUTH_STATE_KEY)
        if not session:
            return None
        if session["expires_at"] > int(time.time()) + 60:
            return session["access_token"]

        try:
            body = self._request(
                "token?grant_type=refresh_token",
                {"refresh_token": session["refresh_token"]},
            )
        except SupabaseAuthError as exc:
            if exc.invalid_token:
                self.sign_out()
                return None
            raise
        self._save_session(body)
        return st.session_state[AUTH_STATE_KEY]["access_token"]

    def render_controls(self):
        session = st.session_state.get(AUTH_STATE_KEY)
        try:
            is_authenticated = bool(session and self.access_token())
        except SupabaseAuthError as exc:
            is_authenticated = False
            st.sidebar.error(str(exc))
        if is_authenticated:
            user = session.get("user", {})
            st.sidebar.caption(user.get("email", "Authenticated"))
            if st.sidebar.button("Sign out", key="supabase_sign_out"):
                self.sign_out()
                st.rerun()
            return

        with st.sidebar.form("supabase_sign_in"):
            st.subheader("Sign in")
            email = st.text_input("Email", key="supabase_email")
            password = st.text_input("Password", type="password", key="supabase_password")
            submitted = st.form_submit_button("Sign in")
        if submitted:
            try:
                self.sign_in(email, password)
                st.rerun()
            except SupabaseAuthError as exc:
                st.sidebar.error(str(exc))

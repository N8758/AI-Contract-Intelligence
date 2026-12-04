import streamlit as st

from frontend.components.auth_screen import render_auth_screen
from frontend.components.theme import apply_theme
from frontend.services.auth_service import (
    AUTH_STATE_KEY,
    SupabaseAuthError,
    SupabaseAuthService,
)

st.set_page_config(
    page_title="AI Contract Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()
auth = SupabaseAuthService()

try:
    access_token = auth.access_token()
    auth_error = None
except SupabaseAuthError as exc:
    access_token = None
    auth_error = str(exc)

if not access_token:
    def render_login():
        render_auth_screen(auth_error)

    page = st.navigation(
        [
            st.Page(
                render_login,
                title="Sign in",
                icon="🔐",
                url_path="auth",
                default=True,
            )
        ],
        position="hidden",
    )
else:
    workspace_pages = [
        st.Page("pages/10_Dashboard.py", title="Dashboard", icon="📊", default=True),
        st.Page("pages/01_Upload.py", title="Upload Contract", icon="⬆️"),
        st.Page("pages/02_Contracts.py", title="Contracts", icon="📄"),
        st.Page("pages/03_ContractDetails.py", title="Contract Details", icon="🔎"),
    ]
    oversight_pages = [
        st.Page("pages/06_ApprovalQueue.py", title="Approvals", icon="✅"),
        st.Page("pages/05_ExceptionQueue.py", title="Exceptions", icon="⚠️"),
        st.Page("pages/07_AuditLogs.py", title="Audit Logs", icon="📋"),
        st.Page("pages/04_AgentTrace.py", title="Agent Trace", icon="🤖"),
        st.Page("pages/08_Replay.py", title="Replay", icon="⏪"),
        st.Page("pages/09_Analytics.py", title="Analytics", icon="📈"),
    ]
    settings_pages = [
        st.Page("pages/11_Settings.py", title="Settings", icon="⚙️"),
    ]
    page = st.navigation(
        {
            "Workspace": workspace_pages,
            "Oversight": oversight_pages,
            "Configuration": settings_pages,
        },
        position="sidebar",
    )

    with st.sidebar:
        st.markdown("### ◈ Contract Intelligence")
        st.caption("AI-assisted review workspace")
        st.divider()
        user = st.session_state.get(AUTH_STATE_KEY, {}).get("user", {})
        st.caption(user.get("email", "Signed in"))
        if st.button("Log out", use_container_width=True, key="application_logout"):
            auth.sign_out()
            st.rerun()

page.run()

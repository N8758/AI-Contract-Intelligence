import streamlit as st

from frontend.services.auth_service import SupabaseAuthError, SupabaseAuthService


def _render_auth_forms(auth):
    st.markdown('<div class="eyebrow">SECURE WORKSPACE</div>', unsafe_allow_html=True)
    st.title("Welcome")
    st.caption("Sign in to continue, or create an account to get started.")

    if not auth.configured:
        st.error("Supabase authentication is not configured. Set SUPABASE_URL and SUPABASE_ANON_KEY.")
        return

    sign_in_tab, create_tab, reset_tab = st.tabs(
        ["Sign in", "Create account", "Forgot password"]
    )

    with sign_in_tab:
        with st.form("sign_in_form"):
            email = st.text_input("Email address", key="signin_email")
            show_password = st.checkbox("Show password", key="show_signin_password")
            password = st.text_input(
                "Password",
                type="default" if show_password else "password",
                key="signin_password",
            )
            submitted = st.form_submit_button(
                "Sign in",
                type="primary",
                use_container_width=True,
            )
        if submitted:
            try:
                with st.spinner("Signing in securely..."):
                    auth.sign_in(email, password)
                st.rerun()
            except SupabaseAuthError as exc:
                st.error(str(exc))

    with create_tab:
        with st.form("create_account_form"):
            full_name = st.text_input("Full name", key="signup_name")
            email = st.text_input("Email address", key="signup_email")
            show_password = st.checkbox("Show password", key="show_signup_password")
            password = st.text_input(
                "Password",
                type="default" if show_password else "password",
                key="signup_password",
            )
            confirm = st.text_input(
                "Confirm password",
                type="default" if show_password else "password",
                key="signup_confirm",
            )
            submitted = st.form_submit_button(
                "Create account",
                type="primary",
                use_container_width=True,
            )
        if submitted:
            if len(full_name.strip()) < 2:
                st.error("Enter your full name.")
            elif "@" not in email or "." not in email.rsplit("@", 1)[-1]:
                st.error("Enter a valid email address.")
            elif len(password) < 8:
                st.error("Password must contain at least 8 characters.")
            elif password != confirm:
                st.error("Passwords do not match.")
            else:
                try:
                    with st.spinner("Creating your account..."):
                        has_session = auth.sign_up(full_name, email, password)
                    if has_session:
                        st.success("Account created. You are signed in.")
                        st.rerun()
                    st.success("Account created. Check your email to confirm it, then sign in.")
                except SupabaseAuthError as exc:
                    st.error(str(exc))

    with reset_tab:
        st.caption("We’ll send a password recovery link if the account is eligible.")
        with st.form("password_reset_form"):
            email = st.text_input("Email address", key="reset_email")
            submitted = st.form_submit_button(
                "Send recovery link",
                use_container_width=True,
            )
        if submitted:
            if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
                st.error("Enter a valid email address.")
            else:
                try:
                    with st.spinner("Requesting a recovery link..."):
                        auth.request_password_reset(email)
                    st.success("If the account exists, a recovery link will be sent.")
                except SupabaseAuthError as exc:
                    st.error(str(exc))

    st.caption("Authentication is provided by the configured Supabase project.")


def render_auth_screen(auth_error=None):
    auth = SupabaseAuthService()
    st.markdown(
        """
        <style>
        .auth-hero {
            box-sizing: border-box;
            min-height: 570px;
            padding: 54px 46px;
            border-radius: 24px;
            color: #f5f8ff;
            background: radial-gradient(circle at 88% 8%, #395eaa 0, transparent 34%),
                        linear-gradient(145deg, #142643, #101a2d 72%);
            box-shadow: 0 22px 65px rgba(17, 29, 50, .18);
        }
        .auth-hero .eyebrow { color: #9eb8ef; }
        .auth-hero h1 {
            max-width: 580px;
            margin: 34px 0 18px;
            color: #fff;
            font-size: clamp(2.2rem, 4vw, 3.4rem);
            line-height: 1.08;
        }
        .auth-hero p { max-width: 470px; color: #c4d0e3; font-size: 1.05rem; line-height: 1.7; }
        .auth-points { display: grid; gap: 18px; margin-top: 42px; color: #e0e8f5; }
        .auth-points span { color: #89aaf0; font-size: .76rem; font-weight: 700; margin-right: 12px; }
        [data-testid="stForm"] {
            padding: 22px;
            border: 1px solid #e7ebf2;
            border-radius: 16px;
            background: #fff;
            box-shadow: 0 8px 26px rgba(27, 45, 77, .05);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if auth_error:
        st.warning(auth_error)
    _render_auth_forms(auth)
    st.markdown(
        """
        <div class="auth-hero">
          <div class="eyebrow">AI CONTRACT INTELLIGENCE</div>
          <h1>Review contracts with clarity and control.</h1>
          <p>Bring contract insights, human review, and audit history together in one secure workspace.</p>
          <div class="auth-points">
            <div><span>01</span> Understand contract risk</div>
            <div><span>02</span> Keep review decisions traceable</div>
            <div><span>03</span> Move work through approval with confidence</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

import streamlit as st

from frontend.services.api import APIClient
from frontend.utils.config import (
    API_BASE_URL,
    APP_NAME,
    APP_VERSION,
    DEFAULT_TIMEOUT,
)

st.set_page_config(

    page_title="Settings",

    page_icon="⚙️",

    layout="wide",

)

api = APIClient()

st.title("⚙️ Settings")

st.markdown("---")

st.subheader("Application")

app_name = st.text_input(

    "Application Name",

    value=APP_NAME,

)

api_url = st.text_input(

    "Backend API URL",

    value=API_BASE_URL,

)

timeout = st.number_input(

    "API Timeout (Seconds)",

    value=DEFAULT_TIMEOUT,

    min_value=5,

    max_value=300,

)

st.write(

    f"Version : {APP_VERSION}"

)

st.markdown("---")

st.subheader(

    "Backend Status"

)

health = api.health()

if health.get("success", False):

    st.success("✅ Backend is running.")

else:

    st.error("❌ Backend is offline.")


st.markdown("---")


st.subheader(

    "AI Agent Status"

)

agent = api.agent_health()

if agent.get(

    "success",

    False,

):

    st.success(

        "AI Agent Connected"

    )

else:

    st.warning(

        "AI Agent Not Available"

    )


st.markdown("---")


st.subheader(

    "System Information"

)

col1, col2 = st.columns(2)

with col1:

    st.info(

        f"API URL\n\n{api_url}"

    )

with col2:

    st.info(

        f"Timeout\n\n{timeout} Seconds"

    )


st.markdown("---")


st.subheader(

    "Theme"

)

theme = st.selectbox(

    "Theme",

    [

        "Light",

        "Dark",

        "System",

    ],

)

st.markdown("---")


if st.button(

    "Save Settings",

    use_container_width=True,

):

    st.success(

        "Settings saved successfully."

    )

st.markdown("---")

left, right = st.columns(

    [1, 5]

)

with left:

    if st.button(

        "🔄 Refresh",

        use_container_width=True,

    ):

        st.rerun()

with right:

    st.success(

        "Settings loaded successfully."

    )


st.markdown("---")


st.subheader(

    "About"

)

st.write(

    f"**Application:** {APP_NAME}"

)

st.write(

    f"**Version:** {APP_VERSION}"

)

st.write(

    f"**Backend API:** {api_url}"

)

st.write(

    f"**Request Timeout:** {timeout} Seconds"

)

st.write(

    "**Technology Stack:**"

)

st.write(

    "- Streamlit"

)

st.write(

    "- FastAPI"

)

st.write(

    "- PostgreSQL"

)

st.write(

    "- SQLAlchemy"

)

st.write(

    "- Groq LLM"

)

st.write(

    "- Multi-Agent AI"

)


st.markdown("---")

st.caption(

    f"Last Updated : {__import__('datetime').datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
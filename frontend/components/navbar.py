import streamlit as st

from frontend.utils.config import (
    APP_NAME,
    APP_VERSION,
)


def render_navbar():

    col1, col2, col3 = st.columns(

        [5, 2, 2]

    )

    with col1:

        st.title(

            APP_NAME

        )

    with col2:

        st.info(

            f"Version {APP_VERSION}"

        )

    with col3:

        st.success(

            "System Online"

        )

    st.markdown("---")
    col1, col2, col3 = st.columns(

        [3, 3, 3]

    )

    with col1:

        st.caption(

            "Backend"

        )

        st.success(

            "🟢 Connected"

        )

    with col2:

        st.caption(

            "Environment"

        )

        st.info(

            "Development"

        )

    with col3:

        st.caption(

            "Current Time"

        )

        st.write(

            __import__("datetime").datetime.now().strftime(

                "%d-%m-%Y %H:%M:%S"

            )

        )

    st.markdown("---")
    col1, col2 = st.columns(

        [1, 8]

    )

    with col1:

        if st.button(

            "🔄 Refresh",

            use_container_width=True,

        ):

            st.rerun()

    with col2:

        st.success(

            "AI Enterprise Contract Intelligence Platform"

        )

    st.markdown("---")

    st.caption(

        "Powered by FastAPI • Streamlit • PostgreSQL • Groq LLM"

    )

    st.caption(

        f"© {__import__('datetime').datetime.now().year} AI Enterprise Contract Intelligence"

    )
import os
import tempfile

import streamlit as st

from frontend.services.upload_service import UploadService


st.set_page_config(

    page_title="Upload Contract",

    page_icon="📄",

    layout="wide",

)

service = UploadService()

st.title("📄 Upload Contract")

st.markdown("---")

uploaded_file = st.file_uploader(

    "Choose Contract",

    type=[

        "pdf",

        "docx",

        "txt",

    ],

)

if uploaded_file:

    st.success(

        f"Selected File : {uploaded_file.name}"

    )

    st.write(

        f"Size : {round(uploaded_file.size / 1024,2)} KB"

    )

    col1, col2 = st.columns(2)

    with col1:

        st.info(

            uploaded_file.type

        )

    with col2:

        st.info(

            uploaded_file.name

        )

    process = st.button(

        "Upload & Process",

        use_container_width=True,

    )

if uploaded_file and process:

    with st.spinner(

        "Uploading contract..."

    ):

        with tempfile.NamedTemporaryFile(

            delete=False,

            suffix=os.path.splitext(

                uploaded_file.name

            )[1],

        ) as temp_file:

            temp_file.write(

                uploaded_file.getbuffer()

            )

            temp_path = temp_file.name

        result = service.upload_and_process(

            temp_path

        )

        os.remove(

            temp_path

        )

    st.markdown("---")

    if result.get(

        "success",

        False,

    ):

        st.success(

            "Contract processed successfully."

        )

        upload = result.get(

            "upload",

            {},

        )

        pipeline = result.get(

            "pipeline",

            {},

        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(

                "Contract ID",

                upload.get(

                    "contract_id",

                    "N/A",

                ),

            )

        with col2:

            st.metric(

                "Pipeline Status",

                "Completed",

            )

        st.subheader(

            "Upload Response"

        )

        st.json(

            upload

        )

        st.subheader(

            "Pipeline Response"

        )

        st.json(

            pipeline

        )

    else:

        st.error(

            result.get(

                "error",

                "Upload failed."

            )

        )
st.markdown("---")

status = service.system_status()

st.subheader("System Status")

col1, col2, col3 = st.columns(3)

with col1:

    backend = status.get("backend", {})

if backend.get("success", False):

    st.success("🟢 Backend Online")

else:

    st.error("🔴 Backend Offline")

with col2:

    agent = status.get(

        "agent",

        {},

    )

    if agent.get(

        "success",

        True,

    ):

        st.success(

            "AI Agent Ready"

        )

    else:

        st.error(

            "AI Agent Offline"

        )

with col3:

    analytics = status.get(

        "analytics",

        {},

    )

    if analytics:

        st.success(

            "Analytics Available"

        )

    else:

        st.warning(

            "Analytics Unavailable"

        )


st.markdown("---")

left, right = st.columns(

    [1, 5]

)

with left:

    if st.button(

        "Refresh",

        use_container_width=True,

    ):

        st.rerun()

with right:

    st.success(

        "Upload page ready."

    )


st.markdown("---")

st.caption(

    f"Last Updated : {__import__('datetime').datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
import streamlit as st
import pandas as pd

from frontend.services.api import APIClient


st.set_page_config(

    page_title="Audit Logs",

    page_icon="📋",

    layout="wide",

)

api = APIClient()

st.title("📋 Audit Logs")

st.markdown("---")

with st.spinner(

    "Loading Audit Logs..."

):

    response = api.get_audits()

audit_logs = response if isinstance(response, list) else response.get("audit_logs", [])

st.subheader("Search Audit Logs")

search = st.text_input(

    "Search by Agent, Action or Status"

)

if search:

    keyword = search.lower()

    audit_logs = [

        log

        for log in audit_logs

        if keyword in str(

            log.get(

                "agent_name",

                "",

            )

        ).lower()

        or keyword in str(

            log.get(

                "action",

                "",

            )

        ).lower()

        or keyword in str(

            log.get(

                "status",

                "",

            )

        ).lower()

    ]
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "Total Logs",

        len(audit_logs),

    )

with col2:

    success = len(

        [

            log

            for log in audit_logs

            if str(

                log.get(

                    "status",

                    "",

                )

            ).upper()

            == "SUCCESS"

        ]

    )

    st.metric(

        "Success",

        success,

    )

with col3:

    failed = len(

        [

            log

            for log in audit_logs

            if str(

                log.get(

                    "status",

                    "",

                )

            ).upper()

            == "FAILED"

        ]

    )

    st.metric(

        "Failed",

        failed,

    )

with col4:

    agents = len(

        set(

            log.get(

                "agent_name",

                "",

            )

            for log in audit_logs

        )

    )

    st.metric(

        "Agents",

        agents,

    )

st.markdown("---")

if audit_logs:

    df = pd.DataFrame(

        audit_logs

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )

    audit_ids = [

        str(

            log.get(

                "id"

            )

        )

        for log in audit_logs

    ]

    selected_audit = st.selectbox(

        "Select Audit Log",

        audit_ids,

    )

    col1, col2 = st.columns(2)

    with col1:

        view = st.button(

            "View Details",

            use_container_width=True,

        )

    with col2:

        refresh = st.button(

            "Refresh",

            use_container_width=True,

        )

else:

    st.info(

        "No audit logs found."

    )

st.markdown("---")

if audit_logs:

    if view:

        selected = next(

            (

                log

                for log in audit_logs

                if str(

                    log.get(

                        "id"

                    )

                )

                == selected_audit

            ),

            None,

        )

        if selected:

            st.subheader(

                "Audit Log Details"

            )

            st.json(

                selected

            )

        else:

            st.warning(

                "Audit log not found."

            )


if 'refresh' in locals() and refresh:

    st.rerun()


st.markdown("---")

col1, col2 = st.columns(

    [1, 5]

)

with col1:

    if st.button(

        "🔄 Reload",

        use_container_width=True,

    ):

        st.rerun()

with col2:

    st.success(

        "Audit Logs loaded successfully."

    )


st.markdown("---")

st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
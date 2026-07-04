import streamlit as st
import pandas as pd

from frontend.services.api import APIClient


st.set_page_config(

    page_title="Agent Trace",

    page_icon="🤖",

    layout="wide",

)

api = APIClient()

st.title("🤖 Agent Trace")

st.markdown("---")

with st.spinner(

    "Loading Agent Traces..."

):

    response = api.get_agent_traces()

traces = response if isinstance(response, list) else response.get("traces", [])

st.subheader("Search Agent Traces")

search = st.text_input(

    "Search by Agent, Model or Status"

)

if search:

    keyword = search.lower()

    traces = [

        trace

        for trace in traces

        if keyword in str(

            trace.get(

                "agent_name",

                "",

            )

        ).lower()

        or keyword in str(

            trace.get(

                "model_name",

                "",

            )

        ).lower()

        or keyword in str(

            trace.get(

                "status",

                "",

            )

        ).lower()

    ]

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "Total Traces",

        len(traces),

    )

with col2:

    success = len(

        [

            t

            for t in traces

            if str(

                t.get(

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

            t

            for t in traces

            if str(

                t.get(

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

    total_tokens = sum(

        int(

            t.get(

                "total_tokens",

                0,

            )

            or 0

        )

        for t in traces

    )

    st.metric(

        "Total Tokens",

        total_tokens,

    )

st.markdown("---")

if traces:

    df = pd.DataFrame(

        traces

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )

    trace_ids = [

        str(

            t.get(

                "id"

            )

        )

        for t in traces

    ]

    selected_trace = st.selectbox(

        "Select Agent Trace",

        trace_ids,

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

        "No agent traces found."

    )

st.markdown("---")

if traces:

    if view:

        selected = next(

            (

                trace

                for trace in traces

                if str(

                    trace.get(

                        "id"

                    )

                )

                == selected_trace

            ),

            None,

        )

        if selected:

            st.subheader(

                "Agent Trace Details"

            )

            st.json(

                selected

            )

        else:

            st.warning(

                "Agent Trace not found."

            )


if "refresh" in locals() and refresh:

    st.rerun()


st.markdown("---")

left, right = st.columns(

    [1, 5]

)

with left:

    if st.button(

        "🔄 Reload",

        use_container_width=True,

    ):

        st.rerun()

with right:

    st.success(

        "Agent Trace loaded successfully."

    )


st.markdown("---")

st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
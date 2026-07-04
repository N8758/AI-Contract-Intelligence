import streamlit as st
import pandas as pd

from frontend.services.upload_service import UploadService


st.set_page_config(

    page_title="Replay",

    page_icon="▶️",

    layout="wide",

)

service = UploadService()

st.title("▶️ Contract Replay")

st.markdown("---")

contract_id = st.text_input(

    "Enter Contract ID",

)

load = st.button(

    "Load Replay",

    use_container_width=True,

)

replay = {}

if load:

    with st.spinner(

        "Loading Replay..."

    ):

        replay = service.replay(

            contract_id,

        )

    if not replay.get(

        "success",

        False,

    ):

        st.error(

            replay.get(

                "error",

                "Replay not found.",

            )

        )
if replay.get(

    "success",

    False,

):

    st.subheader(

        "Replay Summary"

    )

    col1, col2, col3, col4 = st.columns(4)

    token_usage = replay.get(

        "token_usage",

        {},

    )

    with col1:

        st.metric(

            "Audit Logs",

            replay.get(

                "audit_count",

                0,

            ),

        )

    with col2:

        st.metric(

            "Agent Traces",

            replay.get(

                "trace_count",

                0,

            ),

        )

    with col3:

        st.metric(

            "Total Tokens",

            token_usage.get(

                "total_tokens",

                0,

            ),

        )

    with col4:

        st.metric(

            "AI Cost (USD)",

            replay.get(

                "total_cost_usd",

                0,

            ),

        )

    st.markdown("---")

    st.subheader(

        "Token Usage"

    )

    t1, t2, t3 = st.columns(3)

    with t1:

        st.metric(

            "Input Tokens",

            token_usage.get(

                "input_tokens",

                0,

            ),

        )

    with t2:

        st.metric(

            "Output Tokens",

            token_usage.get(

                "output_tokens",

                0,

            ),

        )

    with t3:

        st.metric(

            "Total Tokens",

            token_usage.get(

                "total_tokens",

                0,

            ),

        )

    st.markdown("---")

    timeline = replay.get(

        "timeline",

        [],

    )

    if timeline:

        st.subheader(

            "Replay Timeline"

        )

        df = pd.DataFrame(

            timeline

        )

        st.dataframe(

            df,

            use_container_width=True,

            hide_index=True,

        )

        timeline_index = st.selectbox(

            "Select Timeline Step",

            range(

                len(

                    timeline

                )

            ),

            format_func=lambda i: f"Step {i+1}",

        )

    else:

        st.info(

            "No replay timeline available."

        )

    st.markdown("---")
if replay.get(

    "success",

    False,

):

    timeline = replay.get(

        "timeline",

        [],

    )

    if timeline:

        st.subheader(

            "Timeline Details"

        )

        selected = timeline[

            timeline_index

        ]

        st.json(

            selected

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

        "Replay loaded successfully."

    )


st.markdown("---")


st.subheader(

    "Replay Summary"

)

st.write(

    f"**Contract ID:** {replay.get('contract_id','N/A')}"

)

st.write(

    f"**Audit Records:** {replay.get('audit_count',0)}"

)

st.write(

    f"**Agent Traces:** {replay.get('trace_count',0)}"

)

st.write(

    f"**Total AI Cost:** ${replay.get('total_cost_usd',0)}"

)


st.markdown("---")


st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
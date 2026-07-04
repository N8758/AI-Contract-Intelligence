import streamlit as st
import pandas as pd


def timeline(

    steps,

):

    if not steps:

        st.info(

            "No timeline available."

        )

        return

    st.subheader(

        "Workflow Timeline"

    )

    df = pd.DataFrame(

        steps,

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )
def timeline_step(

    step,

):

    st.markdown(

        f"### {step.get('step_name','Unknown Step')}"

    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.write(

            f"Agent : {step.get('agent_name','N/A')}"

        )

    with col2:

        st.write(

            f"Status : {step.get('status','N/A')}"

        )

    with col3:

        st.write(

            f"Latency : {step.get('latency_ms',0)} ms"

        )

    if step.get(

        "details"

    ):

        st.text_area(

            "Details",

            value=step.get(

                "details"

            ),

            height=120,

            disabled=True,

        )


def workflow_status(

    status,

):

    if str(status).upper() == "SUCCESS":

        st.success(

            "Workflow Completed Successfully"

        )

    elif str(status).upper() == "FAILED":

        st.error(

            "Workflow Failed"

        )

    elif str(status).upper() == "RUNNING":

        st.info(

            "Workflow Running"

        )

    else:

        st.warning(

            status

        )


def execution_summary(

    total_steps,

    completed,

    failed,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(

            "Total Steps",

            total_steps,

        )

    with col2:

        st.metric(

            "Completed",

            completed,

        )

    with col3:

        st.metric(

            "Failed",

            failed,

        )


def token_summary(

    input_tokens,

    output_tokens,

    total_tokens,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(

            "Input Tokens",

            input_tokens,

        )

    with col2:

        st.metric(

            "Output Tokens",

            output_tokens,

        )

    with col3:

        st.metric(

            "Total Tokens",

            total_tokens,

        )
def replay_timeline(

    timeline_data,

):

    st.subheader(

        "Replay Timeline"

    )

    if not timeline_data:

        st.info(

            "No replay timeline available."

        )

        return

    for step in timeline_data:

        timeline_step(

            step,

        )

        st.markdown("---")


def agent_timeline(

    traces,

):

    st.subheader(

        "Agent Execution Timeline"

    )

    if not traces:

        st.info(

            "No agent traces available."

        )

        return

    df = pd.DataFrame(

        traces,

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )


def approval_timeline(

    approvals,

):

    st.subheader(

        "Approval Timeline"

    )

    if not approvals:

        st.info(

            "No approval history available."

        )

        return

    df = pd.DataFrame(

        approvals,

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )


def exception_timeline(

    exceptions,

):

    st.subheader(

        "Exception Timeline"

    )

    if not exceptions:

        st.info(

            "No exception history available."

        )

        return

    df = pd.DataFrame(

        exceptions,

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )
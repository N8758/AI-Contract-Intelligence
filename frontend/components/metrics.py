import streamlit as st


def metric_box(

    title,

    value,

    delta=None,

):

    st.metric(

        label=title,

        value=value,

        delta=delta,

    )


def contracts_metrics(

    total,

    approved,

    pending,

    rejected,

):

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        metric_box(

            "Total Contracts",

            total,

        )

    with col2:

        metric_box(

            "Approved",

            approved,

        )

    with col3:

        metric_box(

            "Pending",

            pending,

        )

    with col4:

        metric_box(

            "Rejected",

            rejected,

        )
def ai_metrics(

    total_tokens,

    total_cost,

    confidence,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        metric_box(

            "Total Tokens",

            f"{total_tokens:,}",

        )

    with col2:

        metric_box(

            "AI Cost (USD)",

            f"${total_cost:.4f}",

        )

    with col3:

        metric_box(

            "Confidence",

            f"{confidence}%",

        )


def audit_metrics(

    audit_logs,

    traces,

    exceptions,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        metric_box(

            "Audit Logs",

            audit_logs,

        )

    with col2:

        metric_box(

            "Agent Traces",

            traces,

        )

    with col3:

        metric_box(

            "Exceptions",

            exceptions,

        )


def approval_metrics(

    approved,

    pending,

    rejected,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        metric_box(

            "Approved",

            approved,

        )

    with col2:

        metric_box(

            "Pending",

            pending,

        )

    with col3:

        metric_box(

            "Rejected",

            rejected,

        )
def system_metrics(

    backend,

    database,

    ai_agent,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        metric_box(

            "Backend",

            backend,

        )

    with col2:

        metric_box(

            "Database",

            database,

        )

    with col3:

        metric_box(

            "AI Agent",

            ai_agent,

        )


def exception_metrics(

    total,

    open_count,

    resolved,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        metric_box(

            "Total Exceptions",

            total,

        )

    with col2:

        metric_box(

            "Open",

            open_count,

        )

    with col3:

        metric_box(

            "Resolved",

            resolved,

        )


def replay_metrics(

    audit_logs,

    traces,

    total_tokens,

    total_cost,

):

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        metric_box(

            "Audit Logs",

            audit_logs,

        )

    with col2:

        metric_box(

            "Agent Traces",

            traces,

        )

    with col3:

        metric_box(

            "Total Tokens",

            total_tokens,

        )

    with col4:

        metric_box(

            "AI Cost (USD)",

            f"${total_cost:.4f}",

        )


def dashboard_metrics(

    contracts,

    approved,

    pending,

    rejected,

    tokens,

    cost,

):

    contracts_metrics(

        contracts,

        approved,

        pending,

        rejected,

    )

    st.markdown("---")

    ai_metrics(

        tokens,

        cost,

        0,

    )
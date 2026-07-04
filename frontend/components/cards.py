import streamlit as st


def metric_card(

    title,

    value,

    delta=None,

):

    st.metric(

        label=title,

        value=value,

        delta=delta,

    )


def success_card(

    title,

    value,

):

    with st.container():

        st.success(

            title

        )

        st.subheader(

            value

        )


def info_card(

    title,

    value,

):

    with st.container():

        st.info(

            title

        )

        st.subheader(

            value

        )
def warning_card(

    title,

    value,

):

    with st.container():

        st.warning(

            title

        )

        st.subheader(

            value

        )


def error_card(

    title,

    value,

):

    with st.container():

        st.error(

            title

        )

        st.subheader(

            value

        )


def status_card(

    title,

    status,

):

    if str(status).upper() in [

        "SUCCESS",

        "APPROVED",

        "ONLINE",

        "HEALTHY",

    ]:

        st.success(

            f"{title}: {status}"

        )

    elif str(status).upper() in [

        "PENDING",

        "WARNING",

    ]:

        st.warning(

            f"{title}: {status}"

        )

    else:

        st.error(

            f"{title}: {status}"

        )


def token_card(

    tokens,

):

    st.metric(

        "Total Tokens",

        f"{tokens:,}"

    )


def cost_card(

    cost,

):

    st.metric(

        "AI Cost",

        f"${cost:.4f}"

    )
def dashboard_cards(

    total_contracts,

    approved,

    pending,

    rejected,

):

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        metric_card(

            "Total Contracts",

            total_contracts,

        )

    with col2:

        success_card(

            "Approved",

            approved,

        )

    with col3:

        warning_card(

            "Pending",

            pending,

        )

    with col4:

        error_card(

            "Rejected",

            rejected,

        )


def analytics_cards(

    total_tokens,

    total_cost,

    confidence,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        token_card(

            total_tokens,

        )

    with col2:

        cost_card(

            total_cost,

        )

    with col3:

        st.metric(

            "Confidence",

            f"{confidence}%",

        )


def system_cards(

    backend,

    database,

    ai_agent,

):

    col1, col2, col3 = st.columns(3)

    with col1:

        status_card(

            "Backend",

            backend,

        )

    with col2:

        status_card(

            "Database",

            database,

        )

    with col3:

        status_card(

            "AI Agent",

            ai_agent,

        )
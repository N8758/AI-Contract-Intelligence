import streamlit as st


def status_badge(

    status,

):

    value = str(

        status

    ).upper()

    if value in [

        "SUCCESS",

        "APPROVED",

        "ONLINE",

        "HEALTHY",

        "COMPLETED",

    ]:

        st.success(

            value,

        )

    elif value in [

        "PENDING",

        "RUNNING",

        "IN_PROGRESS",

    ]:

        st.warning(

            value,

        )

    elif value in [

        "FAILED",

        "ERROR",

        "REJECTED",

        "OFFLINE",

    ]:

        st.error(

            value,

        )

    else:

        st.info(

            value,

        )
def risk_badge(

    risk,

):

    value = str(

        risk

    ).upper()

    if value == "LOW":

        st.success(

            "🟢 LOW"

        )

    elif value == "MEDIUM":

        st.warning(

            "🟡 MEDIUM"

        )

    elif value == "HIGH":

        st.error(

            "🔴 HIGH"

        )

    else:

        st.info(

            value,

        )


def approval_badge(

    approval,

):

    status_badge(

        approval,

    )


def exception_badge(

    exception_status,

):

    value = str(

        exception_status

    ).upper()

    if value == "OPEN":

        st.error(

            "🔴 OPEN"

        )

    elif value == "RESOLVED":

        st.success(

            "🟢 RESOLVED"

        )

    else:

        st.warning(

            value,

        )


def review_badge(

    review_status,

):

    value = str(

        review_status

    ).upper()

    if value == "REVIEWED":

        st.success(

            "✔ REVIEWED"

        )

    elif value == "NOT_REVIEWED":

        st.warning(

            "⌛ NOT REVIEWED"

        )

    else:

        st.info(

            value,

        )
def confidence_badge(

    confidence,

):

    value = float(

        confidence

    )

    if value >= 90:

        st.success(

            f"{value:.2f}%"

        )

    elif value >= 70:

        st.warning(

            f"{value:.2f}%"

        )

    else:

        st.error(

            f"{value:.2f}%"

        )


def agent_badge(

    status,

):

    status_badge(

        status,

    )


def database_badge(

    status,

):

    value = str(

        status

    ).upper()

    if value in [

        "CONNECTED",

        "ONLINE",

        "HEALTHY",

    ]:

        st.success(

            "🟢 DATABASE ONLINE"

        )

    else:

        st.error(

            "🔴 DATABASE OFFLINE"

        )


def backend_badge(

    status,

):

    value = str(

        status

    ).upper()

    if value in [

        "HEALTHY",

        "ONLINE",

        "CONNECTED",

    ]:

        st.success(

            "🟢 BACKEND ONLINE"

        )

    else:

        st.error(

            "🔴 BACKEND OFFLINE"

        )
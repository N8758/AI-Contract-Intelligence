import streamlit as st
import pandas as pd

from frontend.services.api import APIClient


st.set_page_config(

    page_title="Exception Queue",

    page_icon="⚠️",

    layout="wide",

)

api = APIClient()

st.title("⚠️ Exception Queue")

st.markdown("---")

with st.spinner(

    "Loading Exceptions..."

):

    response = api.get_exceptions()

exceptions = (
    response
    if isinstance(response, list)
    else response.get("exceptions", [])
)

st.subheader("Search Exception")

search = st.text_input(

    "Search by Reason Code, Severity or Status"

)

if search:

    keyword = search.lower()

    exceptions = [

        item

        for item in exceptions

        if keyword in str(

            item.get(

                "reason_code",

                "",

            )

        ).lower()

        or keyword in str(

            item.get(

                "severity",

                "",

            )

        ).lower()

        or keyword in str(

            item.get(

                "status",

                "",

            )

        ).lower()

    ]
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "Total Exceptions",

        len(exceptions),

    )

with col2:

    open_count = len(

        [

            e

            for e in exceptions

            if str(

                e.get(

                    "status",

                    "",

                )

            ).upper()

            == "OPEN"

        ]

    )

    st.metric(

        "Open",

        open_count,

    )

with col3:

    resolved_count = len(

        [

            e

            for e in exceptions

            if str(

                e.get(

                    "status",

                    "",

                )

            ).upper()

            == "RESOLVED"

        ]

    )

    st.metric(

        "Resolved",

        resolved_count,

    )

with col4:

    high_count = len(

        [

            e

            for e in exceptions

            if str(

                e.get(

                    "severity",

                    "",

                )

            ).upper()

            == "HIGH"

        ]

    )

    st.metric(

        "High Severity",

        high_count,

    )

st.markdown("---")

if exceptions:

    df = pd.DataFrame(

        exceptions

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )

    exception_ids = [

        str(

            e.get(

                "id"

            )

        )

        for e in exceptions

    ]

    selected_exception = st.selectbox(

        "Select Exception",

        exception_ids,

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

        "No exceptions found."

    )

st.markdown("---")

if exceptions:

    if view:

        selected = next(

            (

                item

                for item in exceptions

                if str(

                    item.get(

                        "id"

                    )

                )

                == selected_exception

            ),

            None,

        )

        if selected:

            st.subheader(

                "Exception Details"

            )

            st.json(

                selected

            )

        else:

            st.warning(

                "Exception not found."

            )


if 'refresh' in locals() and refresh:

    st.rerun()


st.markdown("---")

st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
import streamlit as st
import pandas as pd

from frontend.services.contract_service import ContractService


st.set_page_config(

    page_title="Contracts",

    page_icon="📑",

    layout="wide",

)

service = ContractService()

st.title("📑 Contract Management")

st.markdown("---")

with st.spinner(

    "Loading Contracts..."

):

    response = service.get_all_contracts()

contracts = response if isinstance(response, list) else response.get("contracts", [])
st.subheader("Search Contracts")

search = st.text_input(

    "Search by Contract Number, Vendor or Title"

)

if search:

    result = service.search_contracts(

        search,

    )

    contracts = result.get(

        "contracts",

        [],

    )
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "Total Contracts",

        len(contracts),

    )

with col2:

    approved = len(

        [

            c

            for c in contracts

            if str(

                c.get(

                    "approval_status",

                    "",

                )

            ).upper()

            == "APPROVED"

        ]

    )

    st.metric(

        "Approved",

        approved,

    )

with col3:

    pending = len(

        [

            c

            for c in contracts

            if str(

                c.get(

                    "approval_status",

                    "",

                )

            ).upper()

            == "PENDING"

        ]

    )

    st.metric(

        "Pending",

        pending,

    )

with col4:

    rejected = len(

        [

            c

            for c in contracts

            if str(

                c.get(

                    "approval_status",

                    "",

                )

            ).upper()

            == "REJECTED"

        ]

    )

    st.metric(

        "Rejected",

        rejected,

    )

st.markdown("---")

if contracts:

    df = pd.DataFrame(

        contracts

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )

    ids = [

        str(

            c.get(

                "id"

            )

        )

        for c in contracts

    ]

    selected_contract = st.selectbox(

        "Select Contract",

        ids,

    )

    col1, col2 = st.columns(2)

    with col1:

        view = st.button(

            "View Details",

            use_container_width=True,

        )

    with col2:

        delete = st.button(

            "Delete Contract",

            use_container_width=True,

        )

else:

    st.info(

        "No contracts found."

    )
st.markdown("---")

if contracts:

    if view:

        details = service.get_contract(

            selected_contract,

        )

        st.subheader(

            "Contract Details"

        )

        st.json(

            details

        )

    if delete:

        result = service.delete_contract(

            selected_contract,

        )

        if result.get(

            "success",

            False,

        ):

            st.success(

                "Contract deleted successfully."

            )

            st.rerun()

        else:

            st.error(

                result.get(

                    "error",

                    "Unable to delete contract.",

                )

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

        "Contracts loaded successfully."

    )


st.markdown("---")

st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
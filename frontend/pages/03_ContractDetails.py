import streamlit as st

from frontend.services.contract_service import ContractService


st.set_page_config(

    page_title="Contract Details",

    page_icon="📄",

    layout="wide",

)

service = ContractService()

st.title("📄 Contract Details")

st.markdown("---")

contract_id = st.text_input(

    "Enter Contract ID",

)

load = st.button(

    "Load Contract",

    use_container_width=True,

)

contract = {}

if load:

    with st.spinner(

        "Loading Contract..."

    ):

        response = service.get_contract(

            contract_id,

        )

    if response.get(

        "success",

        False,

    ):

        contract = response.get(

            "contract",

            {},

        )

    else:

        st.error(

            response.get(

                "error",

                "Contract not found.",

            )

        )
if contract:

    st.subheader(

        "Contract Information"

    )

    col1, col2 = st.columns(2)

    with col1:

        st.write(

            f"**Contract Number:** {contract.get('contract_number','N/A')}"

        )

        st.write(

            f"**Vendor:** {contract.get('vendor_name','N/A')}"

        )

        st.write(

            f"**Title:** {contract.get('contract_title','N/A')}"

        )

        st.write(

            f"**Type:** {contract.get('contract_type','N/A')}"

        )

        st.write(

            f"**Owner:** {contract.get('owner','N/A')}"

        )

    with col2:

        st.write(

            f"**Status:** {contract.get('status','N/A')}"

        )

        st.write(

            f"**Approval:** {contract.get('approval_status','N/A')}"

        )

        st.write(

            f"**Review:** {contract.get('review_status','N/A')}"

        )

        st.write(

            f"**Risk Level:** {contract.get('risk_level','N/A')}"

        )

        st.write(

            f"**Confidence:** {contract.get('confidence_score',0)}%"

        )


    st.markdown("---")

    st.subheader(

        "Summary"

    )

    st.text_area(

        "Contract Summary",

        value=contract.get(

            "summary",

            "",

        ),

        height=180,

        disabled=True,

    )


    st.markdown("---")

    st.subheader(

        "Worker Output"

    )

    st.text_area(

        "Worker Analysis",

        value=contract.get(

            "worker_output",

            "",

        ),

        height=220,

        disabled=True,

    )


    st.markdown("---")

    st.subheader(

        "Verifier Output"

    )

    st.text_area(

        "Verifier Analysis",

        value=contract.get(

            "verifier_output",

            "",

        ),

        height=220,

        disabled=True,

    )


    st.markdown("---")
    st.subheader(

        "Notes"

    )

    st.text_area(

        "Contract Notes",

        value=contract.get(

            "notes",

            "",

        ),

        height=150,

        disabled=True,

    )

    st.markdown("---")

    st.subheader(

        "Metadata"

    )

    col1, col2 = st.columns(2)

    with col1:

        st.write(

            f"**Source Type:** {contract.get('source_type','N/A')}"

        )

        st.write(

            f"**Source File:** {contract.get('source_file','N/A')}"

        )

        st.write(

            f"**Currency:** {contract.get('currency','N/A')}"

        )

        st.write(

            f"**Contract Value:** {contract.get('contract_value',0)}"

        )

    with col2:

        st.write(

            f"**Created At:** {contract.get('created_at','N/A')}"

        )

        st.write(

            f"**Updated At:** {contract.get('updated_at','N/A')}"

        )

        st.write(

            f"**Effective Date:** {contract.get('effective_date','N/A')}"

        )

        st.write(

            f"**Expiry Date:** {contract.get('expiry_date','N/A')}"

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

        "Contract details loaded successfully."

    )

st.markdown("---")

st.caption(

    f"Last Updated : {__import__('datetime').datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
import streamlit as st
import pandas as pd

from frontend.services.approval_service import ApprovalService


st.set_page_config(

    page_title="Approval Queue",

    page_icon="✅",

    layout="wide",

)

service = ApprovalService()

st.title("✅ Approval Queue")

st.markdown("---")

with st.spinner(

    "Loading Approvals..."

):

    response = service.get_all_approvals()

approvals = response if isinstance(response, list) else response.get("approvals", [])

st.subheader("Search Approval")

search = st.text_input(

    "Search by Status, Reviewer or Decision"

)

if search:

    keyword = search.lower()

    approvals = [

        item

        for item in approvals

        if keyword in str(

            item.get(

                "status",

                "",

            )

        ).lower()

        or keyword in str(

            item.get(

                "approval_role",

                "",

            )

        ).lower()

        or keyword in str(

            item.get(

                "decision",

                "",

            )

        ).lower()

    ]
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "Total Approvals",

        len(approvals),

    )

with col2:

    pending = len(

        [

            a

            for a in approvals

            if str(

                a.get(

                    "status",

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

with col3:

    approved = len(

        [

            a

            for a in approvals

            if str(

                a.get(

                    "status",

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

with col4:

    rejected = len(

        [

            a

            for a in approvals

            if str(

                a.get(

                    "status",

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

if approvals:

    df = pd.DataFrame(

        approvals

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )

    approval_ids = [

        str(

            item.get(

                "id"

            )

        )

        for item in approvals

    ]

    selected_approval = st.selectbox(

        "Select Approval",

        approval_ids,

    )

    reviewer_id = st.text_input(

        "Reviewer ID"

    )

    comments = st.text_area(

        "Comments"

    )

    col1, col2, col3 = st.columns(3)

    with col1:

        approve = st.button(

            "Approve",

            use_container_width=True,

        )

    with col2:

        reject = st.button(

            "Reject",

            use_container_width=True,

        )

    with col3:

        view = st.button(

            "View Details",

            use_container_width=True,

        )

else:

    st.info(

        "No approvals found."

    )

st.markdown("---")


if approvals:

    selected = next(

        (

            item

            for item in approvals

            if str(

                item.get(

                    "id"

                )

            )

            == selected_approval

        ),

        None,

    )

    if view:

        if selected:

            st.subheader(

                "Approval Details"

            )

            st.json(

                selected

            )

        else:

            st.warning(

                "Approval not found."

            )

    if approve:

        if selected:

            contract_id = selected.get(

                "contract_id"

            )

            result = service.approve_contract(

                contract_id,

                reviewer_id,

                comments,

            )

            if result.get(

                "success",

                False,

            ):

                st.success(

                    "Contract approved successfully."

                )

                st.rerun()

            else:

                st.error(

                    result.get(

                        "error",

                        "Approval failed."

                    )

                )

    if reject:

        if selected:

            contract_id = selected.get(

                "contract_id"

            )

            result = service.reject_contract(

                contract_id,

                reviewer_id,

                comments,

            )

            if result.get(

                "success",

                False,

            ):

                st.success(

                    "Contract rejected successfully."

                )

                st.rerun()

            else:

                st.error(

                    result.get(

                        "error",

                        "Rejection failed."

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

        "Approval Queue loaded successfully."

    )


st.markdown("---")

st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
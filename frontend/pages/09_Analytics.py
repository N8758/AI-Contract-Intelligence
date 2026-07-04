import streamlit as st
import pandas as pd

from frontend.services.analytics_service import AnalyticsService


st.set_page_config(

    page_title="Analytics",

    page_icon="📊",

    layout="wide",

)

service = AnalyticsService()

st.title("📊 Analytics Dashboard")

st.markdown("---")

with st.spinner(

    "Loading Analytics..."

):

    dashboard = service.get_dashboard()

analytics = dashboard.get(

    "analytics",

    {},

)

contracts = analytics.get(

    "contracts",

    {},

)

st.subheader("Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "Contracts",

        contracts.get(

            "total",

            0,

        ),

    )

with col2:

    st.metric(

        "Approved",

        contracts.get(

            "approved",

            0,

        ),

    )

with col3:

    st.metric(

        "Pending",

        contracts.get(

            "pending",

            0,

        ),

    )

with col4:

    st.metric(

        "Rejected",

        contracts.get(

            "rejected",

            0,

        ),

    )

st.markdown("---")

st.subheader("🤖 AI Metrics")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "Total Tokens",

        analytics.get(

            "total_tokens",

            0,

        ),

    )

with col2:

    st.metric(

        "AI Cost (USD)",

        analytics.get(

            "total_ai_cost_usd",

            0,

        ),

    )

with col3:

    st.metric(

        "Average Confidence",

        f'{analytics.get("average_confidence",0)}%',

    )


st.markdown("---")


st.subheader("📋 System Metrics")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "Audit Logs",

        analytics.get(

            "audit_logs",

            0,

        ),

    )

with col2:

    st.metric(

        "Agent Traces",

        analytics.get(

            "agent_traces",

            0,

        ),

    )

with col3:

    st.metric(

        "Exceptions",

        analytics.get(

            "exceptions",

            0,

        ),

    )


st.markdown("---")


st.subheader("📈 Approval Summary")

approval = analytics.get(

    "approvals",

    {},

)

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "Approved",

        approval.get(

            "approved",

            0,

        ),

    )

with col2:

    st.metric(

        "Pending",

        approval.get(

            "pending",

            0,

        ),

    )

with col3:

    st.metric(

        "Rejected",

        approval.get(

            "rejected",

            0,

        ),

    )


st.markdown("---")

status_chart = pd.DataFrame(

    {

        "Status": [

            "Approved",

            "Pending",

            "Rejected",

        ],

        "Count": [

            contracts.get(

                "approved",

                0,

            ),

            contracts.get(

                "pending",

                0,

            ),

            contracts.get(

                "rejected",

                0,

            ),

        ],

    }

)

st.subheader(

    "📊 Contract Status"

)

st.bar_chart(

    status_chart.set_index(

        "Status"

    )

)

st.markdown("---")


ai_chart = pd.DataFrame(

    {

        "Metric": [

            "Tokens",

            "Audit Logs",

            "Agent Traces",

            "Exceptions",

        ],

        "Value": [

            analytics.get(

                "total_tokens",

                0,

            ),

            analytics.get(

                "audit_logs",

                0,

            ),

            analytics.get(

                "agent_traces",

                0,

            ),

            analytics.get(

                "exceptions",

                0,

            ),

        ],

    }

)

st.subheader(

    "🤖 AI Usage"

)

st.bar_chart(

    ai_chart.set_index(

        "Metric"

    )

)

st.markdown("---")


cost_df = pd.DataFrame(

    {

        "Category": [

            "AI Cost",

        ],

        "USD": [

            analytics.get(

                "total_ai_cost_usd",

                0,

            ),

        ],

    }

)

st.subheader(

    "💰 Cost Analysis"

)

st.dataframe(

    cost_df,

    use_container_width=True,

    hide_index=True,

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

        "Analytics loaded successfully."

    )


st.markdown("---")

st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)

st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
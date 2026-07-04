import streamlit as st
import pandas as pd

from frontend.services.analytics_service import AnalyticsService


st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

service = AnalyticsService()

st.title("📊 AI Enterprise Contract Intelligence Dashboard")
st.markdown("---")


with st.spinner("Loading Dashboard..."):

    analytics = service.get_dashboard()

    contracts = service.get_contracts()

    health = service.get_backend_health()


dashboard = analytics.get("analytics", {})

contract_stats = dashboard.get("contracts", {})

# =====================================================
# CONTRACT METRICS
# =====================================================

st.subheader("📑 Contract Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "Total Contracts",

        contract_stats.get("total", 0),

    )

with col2:

    st.metric(

        "Approved",

        contract_stats.get("approved", 0),

    )

with col3:

    st.metric(

        "Pending",

        contract_stats.get("pending", 0),

    )

with col4:

    st.metric(

        "Rejected",

        contract_stats.get("rejected", 0),

    )


st.divider()


# =====================================================
# AI METRICS
# =====================================================

st.subheader("🤖 AI Analytics")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "Average Confidence",

        f'{dashboard.get("average_confidence", 0)}%',

    )

with col2:

    st.metric(

        "AI Cost (USD)",

        dashboard.get(

            "total_ai_cost_usd",

            0,

        ),

    )

with col3:

    st.metric(

        "Total Tokens",

        dashboard.get(

            "total_tokens",

            0,

        ),

    )


st.divider()


# =====================================================
# SYSTEM METRICS
# =====================================================

st.subheader("⚙️ System Information")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "Audit Logs",

        dashboard.get(

            "audit_logs",

            0,

        ),

    )

with col2:

    st.metric(

        "Agent Traces",

        dashboard.get(

            "agent_traces",

            0,

        ),

    )

with col3:

    st.metric(

        "Exceptions",

        dashboard.get(

            "exceptions",

            0,

        ),

    )


st.divider()


# =====================================================
# BACKEND HEALTH
# =====================================================

st.subheader("🟢 Backend Status")

if health:

    left, right = st.columns(2)

    with left:

        st.success(

            f'Backend Status : {health.get("status","Unknown")}'

        )

    with right:

        st.success(

            f'Database : {health.get("database","Unknown")}'

        )

else:

    st.error(

        "Unable to connect to backend."

    )


st.divider()

# =====================================================
# RECENT CONTRACTS
# =====================================================

st.subheader("📄 Recent Contracts")

contract_list = contracts if isinstance(contracts, list) else contracts.get("contracts", [])

if contract_list:

    df = pd.DataFrame(

        contract_list

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )

else:

    st.info(

        "No contracts available."

    )


st.divider()


# =====================================================
# CHARTS
# =====================================================

left, right = st.columns(2)


with left:

    st.subheader("📊 Contract Status")

    status_df = pd.DataFrame(

        {

            "Status": [

                "Approved",

                "Pending",

                "Rejected",

            ],

            "Count": [

                contract_stats.get(

                    "approved",

                    0,

                ),

                contract_stats.get(

                    "pending",

                    0,

                ),

                contract_stats.get(

                    "rejected",

                    0,

                ),

            ],

        }

    )

    st.bar_chart(

        status_df.set_index(

            "Status"

        )

    )


with right:

    st.subheader("🤖 AI Usage")

    ai_df = pd.DataFrame(

        {

            "Metric": [

                "Tokens",

                "Audits",

                "Agent Traces",

                "Exceptions",

            ],

            "Value": [

                dashboard.get(

                    "total_tokens",

                    0,

                ),

                dashboard.get(

                    "audit_logs",

                    0,

                ),

                dashboard.get(

                    "agent_traces",

                    0,

                ),

                dashboard.get(

                    "exceptions",

                    0,

                ),

            ],

        }

    )

    st.bar_chart(

        ai_df.set_index(

            "Metric"

        )

    )


st.divider()


# =====================================================
# REFRESH
# =====================================================

col1, col2 = st.columns(

    [1, 5]

)

with col1:

    if st.button(

        "🔄 Refresh"

    ):

        st.rerun()

with col2:

    st.success(

        "Dashboard loaded successfully."

    )


st.divider()


# =====================================================
# LAST UPDATED
# =====================================================

st.caption(

    f"Last Updated : {pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}"

)


st.caption(

    "AI Enterprise Contract Intelligence Platform • Version 1.0"

)
import pandas as pd
import streamlit as st

from frontend.services.api import APIClient

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
api = APIClient()

st.markdown('<div class="eyebrow">OVERVIEW</div>', unsafe_allow_html=True)
st.title("Contract workspace")
st.caption("A current view of contract review, risk, and activity in your organization.")

left, right = st.columns([5, 1.5])
with left:
    st.markdown("### Review at a glance")
with right:
    st.page_link(
        "pages/01_Upload.py",
        label="＋ Upload contract",
        use_container_width=True,
    )

with st.spinner("Loading organization contracts..."):
    response = api.get_contracts()

if isinstance(response, dict) and response.get("error"):
    st.error(response["error"])
    if "organization" in str(response["error"]).lower():
        st.info("Ask an administrator to add your Supabase user to an active organization.")
    st.stop()
if not isinstance(response, list):
    st.error("The contracts endpoint returned an unexpected response.")
    st.stop()

contracts = response
status_values = [str(item.get("approval_status", "")).upper() for item in contracts]
risk_values = [str(item.get("risk_level", "")).upper() for item in contracts]
total = len(contracts)
pending = sum(value in {"PENDING", "AWAITING_HUMAN_APPROVAL"} for value in status_values)
approved = status_values.count("APPROVED")
rejected = status_values.count("REJECTED")
high_risk = risk_values.count("HIGH")

metric_rows = [
    ("Total contracts", total),
    ("Pending reviews", pending),
    ("Approved", approved),
    ("Rejected", rejected),
    ("High-risk contracts", high_risk),
]
for start in (0, 3):
    cols = st.columns(3)
    for col, (label, value) in zip(cols, metric_rows[start : start + 3]):
        with col:
            st.metric(label, value)

st.divider()
overview_col, risk_col = st.columns([1.25, 1])
with overview_col:
    st.subheader("Contract review status")
    if contracts:
        review_counts = pd.Series(
            [str(item.get("review_status") or "Unknown").replace("_", " ").title() for item in contracts]
        ).value_counts()
        st.bar_chart(review_counts)
    else:
        st.info("No contracts yet. Upload a contract to begin your first review.")

with risk_col:
    st.subheader("Risk distribution")
    known_risks = [
        {"Risk": risk.title(), "Contracts": risk_values.count(risk)}
        for risk in ("HIGH", "MEDIUM", "LOW")
        if risk_values.count(risk)
    ]
    if known_risks:
        st.bar_chart(pd.DataFrame(known_risks).set_index("Risk"))
    else:
        st.info("Risk data will appear after contract analysis.")

st.divider()
recent_col, activity_col = st.columns([1.35, 1])
with recent_col:
    st.subheader("Recent contracts")
    if contracts:
        recent = sorted(
            contracts,
            key=lambda item: str(item.get("created_at") or item.get("updated_at") or ""),
            reverse=True,
        )[:6]
        table = pd.DataFrame(
            [
                {
                    "Contract": item.get("contract_title") or item.get("contract_number", "Untitled"),
                    "Vendor": item.get("vendor_name") or "—",
                    "Review": str(item.get("review_status") or "—").replace("_", " ").title(),
                    "Risk": item.get("risk_level") or "—",
                    "Updated": item.get("updated_at") or item.get("created_at") or "—",
                }
                for item in recent
            ]
        )
        st.dataframe(table, use_container_width=True, hide_index=True)
    else:
        st.info("Your recent contracts will appear here.")

with activity_col:
    st.subheader("Recent activity")
    if contracts:
        for item in sorted(
            contracts,
            key=lambda value: str(value.get("updated_at") or value.get("created_at") or ""),
            reverse=True,
        )[:5]:
            title = item.get("contract_title") or item.get("contract_number") or "Contract"
            status = str(item.get("review_status") or item.get("status") or "Updated").replace("_", " ").title()
            timestamp = item.get("updated_at") or item.get("created_at") or ""
            st.markdown(f"**{status}** · {title}")
            if timestamp:
                st.caption(str(timestamp))
    else:
        st.info("Activity will appear when contracts enter the workspace.")

st.caption("Dashboard values are calculated from the authenticated organization's contract list.")

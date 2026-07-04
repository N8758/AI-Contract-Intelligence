import streamlit as st
import pandas as pd


def bar_chart(

    data,

    x,

    y,

    title,

):

    st.subheader(

        title,

    )

    df = pd.DataFrame(

        data,

    )

    st.bar_chart(

        df.set_index(

            x,

        )[y]

    )


def line_chart(

    data,

    x,

    y,

    title,

):

    st.subheader(

        title,

    )

    df = pd.DataFrame(

        data,

    )

    st.line_chart(

        df.set_index(

            x,

        )[y]

    )
def area_chart(

    data,

    x,

    y,

    title,

):

    st.subheader(

        title,

    )

    df = pd.DataFrame(

        data,

    )

    st.area_chart(

        df.set_index(

            x,

        )[y]

    )


def token_chart(

    total_tokens,

):

    chart = pd.DataFrame(

        {

            "Metric": [

                "Tokens",

            ],

            "Value": [

                total_tokens,

            ],

        }

    )

    st.subheader(

        "Token Usage"

    )

    st.bar_chart(

        chart.set_index(

            "Metric"

        )

    )


def cost_chart(

    total_cost,

):

    chart = pd.DataFrame(

        {

            "Metric": [

                "AI Cost",

            ],

            "Value": [

                total_cost,

            ],

        }

    )

    st.subheader(

        "AI Cost"

    )

    st.bar_chart(

        chart.set_index(

            "Metric"

        )

    )


def contract_status_chart(

    approved,

    pending,

    rejected,

):

    chart = pd.DataFrame(

        {

            "Status": [

                "Approved",

                "Pending",

                "Rejected",

            ],

            "Count": [

                approved,

                pending,

                rejected,

            ],

        }

    )

    st.subheader(

        "Contract Status"

    )

    st.bar_chart(

        chart.set_index(

            "Status"

        )

    )
def confidence_chart(

    confidence,

):

    chart = pd.DataFrame(

        {

            "Metric": [

                "Confidence",

            ],

            "Value": [

                confidence,

            ],

        }

    )

    st.subheader(

        "Confidence Score"

    )

    st.bar_chart(

        chart.set_index(

            "Metric"

        )

    )


def analytics_chart(

    audit_logs,

    agent_traces,

    exceptions,

):

    chart = pd.DataFrame(

        {

            "Metric": [

                "Audit Logs",

                "Agent Traces",

                "Exceptions",

            ],

            "Value": [

                audit_logs,

                agent_traces,

                exceptions,

            ],

        }

    )

    st.subheader(

        "System Analytics"

    )

    st.bar_chart(

        chart.set_index(

            "Metric"

        )

    )


def approval_chart(

    approved,

    pending,

    rejected,

):

    chart = pd.DataFrame(

        {

            "Approval": [

                "Approved",

                "Pending",

                "Rejected",

            ],

            "Count": [

                approved,

                pending,

                rejected,

            ],

        }

    )

    st.subheader(

        "Approval Summary"

    )

    st.bar_chart(

        chart.set_index(

            "Approval"

        )

    )


def exception_chart(

    open_count,

    resolved_count,

):

    chart = pd.DataFrame(

        {

            "Status": [

                "Open",

                "Resolved",

            ],

            "Count": [

                open_count,

                resolved_count,

            ],

        }

    )

    st.subheader(

        "Exception Summary"

    )

    st.bar_chart(

        chart.set_index(

            "Status"

        )

    )


def system_chart(

    backend,

    database,

    ai_agent,

):

    chart = pd.DataFrame(

        {

            "Component": [

                "Backend",

                "Database",

                "AI Agent",

            ],

            "Status": [

                1 if backend else 0,

                1 if database else 0,

                1 if ai_agent else 0,

            ],

        }

    )

    st.subheader(

        "System Health"

    )

    st.bar_chart(

        chart.set_index(

            "Component"

        )

    )
    
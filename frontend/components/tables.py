import streamlit as st
import pandas as pd


def show_table(

    data,

):

    if not data:

        st.info(

            "No data available."

        )

        return

    df = pd.DataFrame(

        data

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )


def contracts_table(

    contracts,

):

    show_table(

        contracts,

    )


def approvals_table(

    approvals,

):

    show_table(

        approvals,

    )


def exceptions_table(

    exceptions,

):

    show_table(

        exceptions,

    )
def audit_table(

    audit_logs,

):

    show_table(

        audit_logs,

    )


def trace_table(

    traces,

):

    show_table(

        traces,

    )


def replay_table(

    replay,

):

    show_table(

        replay,

    )


def analytics_table(

    analytics,

):

    show_table(

        analytics,

    )


def select_row(

    data,

    key="id",

    label="Select Record",

):

    if not data:

        return None

    values = [

        str(

            item.get(

                key,

                "",

            )

        )

        for item in data

    ]

    return st.selectbox(

        label,

        values,

    )
import io


def details_table(

    data,

):

    if not data:

        st.info(

            "No details available."

        )

        return

    st.json(

        data,

    )


def summary_table(

    summary,

):

    if not summary:

        st.info(

            "No summary available."

        )

        return

    df = pd.DataFrame(

        list(summary.items()),

        columns=[

            "Metric",

            "Value",

        ],

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True,

    )


def export_table_csv(

    data,

    filename="export.csv",

):

    if not data:

        st.warning(

            "No data available for export."

        )

        return

    df = pd.DataFrame(

        data,

    )

    csv = df.to_csv(

        index=False,

    ).encode(

        "utf-8",

    )

    st.download_button(

        label="📥 Download CSV",

        data=csv,

        file_name=filename,

        mime="text/csv",

        use_container_width=True,

    )
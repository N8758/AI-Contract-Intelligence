import streamlit as st


def apply_theme():
    st.markdown(
        """
        <style>
        :root {
            --ink: #17243b;
            --muted: #6f7d92;
            --accent: #2864dc;
            --surface: #ffffff;
            --line: #e7ebf2;
        }
        .stApp { background: #f5f7fb; color: var(--ink); }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stSidebar"] {
            background: #111d32;
            border-right: 1px solid #25334b;
        }
        [data-testid="stSidebar"] * { color: #e8eef8; }
        [data-testid="stSidebar"] button { border-color: #3c4b65; }
        h1, h2, h3 { color: var(--ink); letter-spacing: -0.025em; }
        [data-testid="stMetric"] {
            background: var(--surface);
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 18px 20px;
            box-shadow: 0 5px 18px rgba(27, 45, 77, 0.045);
        }
        [data-testid="stMetricLabel"] p { color: var(--muted); font-weight: 600; }
        div.stButton > button, div.stFormSubmitButton > button {
            border-radius: 10px;
            min-height: 42px;
            font-weight: 600;
            transition: all .15s ease;
        }
        div.stButton > button[kind="primary"],
        [data-testid="stFormSubmitButton"] button[kind="primary"] {
            background: var(--accent);
            border-color: var(--accent);
        }
        [data-testid="stDataFrame"] {
            border: 1px solid var(--line);
            border-radius: 12px;
            overflow: hidden;
        }
        [data-testid="stFileUploader"] section {
            border: 1px dashed #9aacc8;
            border-radius: 14px;
            background: #fbfcff;
        }
        @media (max-width: 800px) {
            [data-testid="stHorizontalBlock"] {
                flex-wrap: wrap !important;
            }
            [data-testid="stHorizontalBlock"] > [data-testid="column"] {
                box-sizing: border-box;
                flex: 1 1 100% !important;
                min-width: 100% !important;
                width: 100% !important;
            }
        }
        .eyebrow {
            color: #557097;
            font-size: .75rem;
            font-weight: 700;
            letter-spacing: .12em;
            text-transform: uppercase;
        }
        .muted-copy { color: var(--muted); }
        </style>
        """,
        unsafe_allow_html=True,
    )

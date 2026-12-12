import streamlit as st


_STYLE = """
<style>
:root {
    --ink: #172437;
    --muted: #64748b;
    --accent: #0e7490;
    --accent-soft: #e6f4f6;
    --line: #e2e8f0;
    --surface: #ffffff;
    --canvas: #f4f7fb;
}

.stApp {
    background: var(--canvas);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: rgba(244, 247, 251, 0.92);
}

.block-container {
    max-width: 1440px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #101c2c;
    border-right: 1px solid #223247;
    width: 17.5rem !important;
    min-width: 17.5rem !important;
}

[data-testid="stSidebar"] > div:first-child {
    width: 17.5rem !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span {
    color: #cbd5e1;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 9px;
    padding: 0.3rem 0.55rem;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(148, 163, 184, 0.12);
}

.app-brand {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.5rem 0 1.6rem;
}

.app-brand-mark {
    display: grid;
    place-items: center;
    width: 2.45rem;
    height: 2.45rem;
    border: 1px solid rgba(103, 232, 249, 0.28);
    border-radius: 10px;
    background: rgba(14, 116, 144, 0.25);
    color: #a5f3fc;
    font-size: 0.82rem;
    font-weight: 750;
    letter-spacing: 0.04em;
}

.app-brand-name {
    color: #f8fafc;
    font-size: 0.95rem;
    font-weight: 700;
    line-height: 1.25;
}

.app-brand-subtitle {
    color: #94a3b8;
    font-size: 0.72rem;
    margin-top: 0.22rem;
}

.sidebar-section-label {
    color: #718198;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.13em;
    margin: 0.2rem 0 0.55rem;
    text-transform: uppercase;
}

.sidebar-footer {
    border-top: 1px solid #26364a;
    color: #94a3b8;
    font-size: 0.72rem;
    line-height: 1.55;
    margin-top: 2rem;
    padding-top: 1rem;
}

h1, h2, h3 {
    color: var(--ink);
    letter-spacing: -0.025em;
}

h1 {
    font-size: 2rem !important;
    font-weight: 720 !important;
    margin-bottom: 0.25rem !important;
}

h2 {
    font-size: 1.2rem !important;
    font-weight: 680 !important;
    margin-top: 1.45rem !important;
}

h3 {
    font-size: 0.98rem !important;
    font-weight: 650 !important;
}

[data-testid="stCaptionContainer"] p {
    color: var(--muted);
}

[data-testid="stMetric"] {
    min-height: 7rem;
    padding: 1.05rem 1.15rem;
    border: 1px solid var(--line);
    border-radius: 13px;
    background: var(--surface);
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.035);
}

[data-testid="stMetricLabel"] p {
    color: var(--muted);
    font-size: 0.78rem;
    font-weight: 600;
    white-space: normal;
    overflow: visible;
    text-overflow: clip;
}

[data-testid="stMetricValue"] {
    color: var(--ink);
    font-size: 1.55rem;
    font-weight: 700;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: var(--line);
    border-radius: 14px;
    background: var(--surface);
}

[data-testid="stAlert"] {
    border-radius: 11px;
}

[data-testid="stDataFrame"],
[data-testid="stImage"] {
    border-radius: 12px;
}

[data-testid="stDownloadButton"] button,
[data-testid="stButton"] button {
    border-radius: 9px;
    font-weight: 650;
}

[data-testid="stDownloadButton"] button[kind="primary"],
[data-testid="stButton"] button[kind="primary"] {
    background: var(--accent);
    border-color: var(--accent);
}

hr {
    border-color: var(--line);
}
</style>
"""


def apply_theme():
    st.markdown(_STYLE, unsafe_allow_html=True)

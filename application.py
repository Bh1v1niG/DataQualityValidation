from html import escape

import streamlit as st
from modules import (
    Home, Connections, SchemaValidator, FileGenerator, FileComparator,
    FactMetrics, KeysValidator, ColourFilter, ValidationReportGenerator,
    MIDFileValidator, AIIntegration, AppStatistics,
)
from auth import auth

st.set_page_config(page_title="DQ Validation Hub", page_icon="📊", layout="wide")

# ── Global UI scale ─────────────────────────────────────────────────────────
# 1.0 = Streamlit default. 0.8 looks like browser zoom at 80%, 0.7 like 70%.
# Scales all text and spacing, so no manual browser zoom is needed.
UI_SCALE = 0.8
st.markdown(
    f"<style>html {{ font-size: {round(16 * UI_SCALE, 1)}px !important; }}</style>",
    unsafe_allow_html=True,
)

auth.require_auth()

# ── Compact layout (applies after login) ────────────────────────────────────
# Removes the large empty space at the top and tightens headings and spacing,
# so most screens fit without scrolling.
st.markdown(
    """
    <style>
    /* page padding */
    [data-testid="stMainBlockContainer"], .block-container {
        padding-top: 0.75rem !important;
        padding-bottom: 1rem !important;
    }
    /* Streamlit top bar (Share / menu): keep it, but make it slim */
    [data-testid="stHeader"] {
        height: 2.2rem !important;
        background: transparent !important;
    }
    /* sidebar top gap */
    [data-testid="stSidebarHeader"] {
        height: 2rem !important;
        padding: 0.4rem 1rem !important;
    }
    [data-testid="stSidebarUserContent"] {
        padding-top: 0.25rem !important;
    }
    /* headings */
    h1 { font-size: 1.8rem !important; padding: 0 0 0.4rem 0 !important; line-height: 1.2 !important; }
    h2 { font-size: 1.4rem !important; padding: 0.4rem 0 0.3rem 0 !important; }
    h3 { font-size: 1.15rem !important; padding: 0.3rem 0 0.2rem 0 !important; }
    /* spacing between elements */
    [data-testid="stVerticalBlock"] { gap: 0.6rem !important; }
    hr { margin: 0.6rem 0 !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <style>
    .st-key-user-header [data-testid="stHorizontalBlock"] {
        align-items: stretch;
        gap: 0.65rem;
    }
    .user-badge {
        min-height: 2.1rem;
        display: flex;
        align-items: center;
        justify-content: flex-end;
        gap: 0.45rem;
        white-space: nowrap;
        color: #234357;
        font-size: 0.88rem;
    }
    .user-badge strong {
        font-weight: 700;
    }
    .user-badge-role {
        color: #718695;
        font-size: 0.8rem;
    }
    .st-key-user-header [data-testid="stButton"] {
        display: flex;
        justify-content: flex-end;
    }
    .st-key-user-header [data-testid="stBaseButton-secondary"] {
        min-height: 2.1rem;
        padding: 0.35rem 1rem;
        border: 1px solid #12636a;
        border-radius: 9px;
        color: #ffffff !important;
        background: #12636a !important;
        font-weight: 650;
        transition: background 150ms ease, box-shadow 150ms ease;
    }
    .st-key-user-header [data-testid="stBaseButton-secondary"]:hover {
        border-color: #0e5057;
        color: #ffffff !important;
        background: #0e5057 !important;
        box-shadow: 0 4px 12px rgba(18, 99, 106, 0.2);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container(key="user-header"):
    header_spacer, user_info, logout_column = st.columns([8, 2.5, 1.3], gap="small")
    with user_info:
        username = escape(str(st.session_state.get("username", "")))
        role = escape(str(st.session_state.get("role", "")))
        st.markdown(
            f'<div class="user-badge"><strong>{username}</strong>'
            f'<span class="user-badge-role">· {role}</span></div>',
            unsafe_allow_html=True,
        )
    with logout_column:
        if st.button("Logout", use_container_width=True, key="logout"):
            auth.logout()

with st.sidebar:
    st.markdown('<div class="sidebar-logo"><span class="dot"></span>DQ Validation Hub</div>', unsafe_allow_html=True)
    nav_options = [
        "🏠  Home",
        "🤖  AI DQ Orchestrator (Work In Progress)",
        "📋  Validation Report Generator",
        "🔍  Schema Validator",
        "📄  File Generator",
        "🔄  File Comparator",
        "📑  File Validator",
        "📊  Fact Metric Validator",
        "🔑  Keys Validator",
        "🎨  Colour Record Filter",
        "📈  Application Statistics",
        "🔌  Connections",
    ]

    if "main_navigation" not in st.session_state:
        st.session_state["main_navigation"] = "🏠  Home"

    page = st.radio("Navigate", nav_options, label_visibility="collapsed", key="main_navigation")

pages = {
    "🏠  Home":                        Home,
    "🤖  AI DQ Orchestrator (Work In Progress)":          AIIntegration,
    "📋  Validation Report Generator": ValidationReportGenerator,
    "🔍  Schema Validator":            SchemaValidator,
    "📄  File Generator":              FileGenerator,
    "🔄  File Comparator":             FileComparator,
    "📑  File Validator":              MIDFileValidator,
    "📊  Fact Metric Validator":       FactMetrics,
    "🔑  Keys Validator":              KeysValidator,
    "🎨  Colour Record Filter":        ColourFilter,
    "📈  Application Statistics":       AppStatistics,
    "🔌  Connections":                 Connections,
}

pages[page].run()

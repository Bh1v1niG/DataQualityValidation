import streamlit as st
from connections.connection_manager import load_profiles

def render_picker(label: str, key: str) -> dict:
    profiles = load_profiles()
    if not profiles:
        st.warning("No profiles saved. Go to Connections.", icon="🔌")
        return {}

    options = ["— select a profile —"] + list(profiles.keys())
    selected = st.selectbox(label, options, key=f"picker_{key}")

    if selected == "— select a profile —":
        return {}

    p = profiles[selected]
    st.caption(f"🔵 **{p.get('type')}** · {p.get('server', p.get('dsn'))}")
    return p

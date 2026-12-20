"""Teacher-facing entry point for private deployment from GitHub."""

from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="BankLab | Financial Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.html("""<style>
.stMainBlockContainer, .block-container {padding:0!important;max-width:none!important}
[data-testid="stHeader"] {height:0;background:transparent}
[data-testid="stToolbar"] {top:auto!important;bottom:0!important;right:0!important}
[data-testid="stIframe"] iframe, iframe {height:100dvh!important;border:none!important;display:block}
[data-testid="stIframe"] {height:100dvh!important}
</style>""")
st.iframe(
    Path(__file__).with_name("index.html"),
    height=920,
    alt="BankLab interactive dashboard",
)

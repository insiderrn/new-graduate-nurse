from pathlib import Path
import streamlit as st

st.set_page_config(page_title="New Graduate Nurse: Simple Guide to Your First Job", page_icon="🩺", layout="centered")

st.markdown("""
<style>
.block-container {max-width: 820px; padding-top: 2.5rem;}
[data-testid="stVerticalBlock"] {gap: 0.5rem;}
[data-testid="stMarkdownContainer"] p {margin-bottom: 0.6rem; line-height: 1.6;}
[data-testid="stMarkdownContainer"] h2 {font-size: 1.5rem; padding: 1.1rem 0 0.3rem;}
[data-testid="stMarkdownContainer"] h3 {font-size: 1.15rem; padding: 0.6rem 0 0.2rem;}
[data-testid="stMarkdownContainer"] li {margin: 0.1rem 0;}
[data-testid="stMarkdownContainer"] img {max-width: 100%; border-radius: 8px;}
</style>
""", unsafe_allow_html=True)

st.title("New Graduate Nurse: A Simple Guide to Your First Job")
st.markdown(Path(__file__).with_name("article.md").read_text(encoding="utf-8"))

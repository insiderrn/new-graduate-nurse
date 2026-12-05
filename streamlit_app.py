from pathlib import Path
import streamlit as st

st.set_page_config(page_title="New Graduate Nurse: Simple Guide to Your First Job", page_icon="🩺", layout="centered")

st.title("New Graduate Nurse: A Simple Guide to Your First Job")
st.write("New graduate nurse? Learn how to find your first RN job, write a clear resume, prepare for interviews and handle your first months with confidence.")
st.markdown(Path(__file__).with_name("article.md").read_text(encoding="utf-8"))

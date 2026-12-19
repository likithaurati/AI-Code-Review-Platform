
import streamlit as st

def show_result(title, result):
    st.subheader(title)
    st.markdown(result)

def clear_input():
    st.session_state["code_input"] = ""

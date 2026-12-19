

import streamlit as st
from utils.database import get_reviews

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Code Review Dashboard")
st.write("Welcome to your smart code analysis workspace!")

st.divider()

reviews = get_reviews()

total_reviews = len(reviews)

bugs_checked = sum(
    1 for review in reviews
    if review[4] == "Bug Detection"
)

optimizations = sum(
    1 for review in reviews
    if review[4] == "Optimization"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Reviews", total_reviews)

with col2:
    st.metric("Bug Analysis", bugs_checked)

with col3:
    st.metric("Optimizations", optimizations)

st.divider()

st.subheader("🚀 Platform Features")

col1, col2 = st.columns(2)

with col1:
    st.info("📝 Code Review")
    st.info("🐞 Bug Detection")

with col2:
    st.info("⚡ Code Optimization")
    st.info("📚 Review History")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style="background:#211c4a;padding:25px;
    border:1px solid #7c3aed;border-radius:15px;">
    <h3 style="color:#c4b5fd;">📝 Code Review</h3>
    <p style="color:white;">Analyse your source code with AI.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#211c4a;padding:25px;
    border:1px solid #7c3aed;border-radius:15px;">
    <h3 style="color:#c4b5fd;">🐞 Bug Detection</h3>
    <p style="color:white;">Find errors in your code.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:#211c4a;padding:25px;
    border:1px solid #2563eb;border-radius:15px;">
    <h3 style="color:#c4b5fd;">⚡ Code Optimization</h3>
    <p style="color:white;">Improve code performance.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#211c4a;padding:25px;
    border:1px solid #2563eb;border-radius:15px;">
    <h3 style="color:#c4b5fd;">📚 Review History</h3>
    <p style="color:white;">View previous reviews.</p>
    </div>
    """, unsafe_allow_html=True)


st.caption("AI Code Review Platform | Dashboard")

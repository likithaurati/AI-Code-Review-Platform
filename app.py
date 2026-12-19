

import streamlit as st
from utils.database import create_table, get_reviews

# Page Configuration
st.set_page_config(
    page_title="AI Code Review Platform",
    page_icon="💻",
    layout="wide"
)

# Load CSS
def load_css():
    with open("assets/style.css", "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# Initialize Database
create_table()

# Fetch Review Data
reviews = get_reviews()

total_reviews = len(reviews)

bugs_detected = sum(
    1 for review in reviews
    if review[4] == "Bug Detection"
)

optimizations = sum(
    1 for review in reviews
    if review[4] == "Optimization"
)

# Main Title - Only Once
st.markdown("""
<h1 style="color:#c4b5fd;">
💻 AI Code Review Platform
</h1>
<p style="color:#94a3b8;font-size:18px;">
Your Intelligent Coding Assistant
</p>
""", unsafe_allow_html=True)

# Welcome Banner
st.markdown("""
<div style="
background:linear-gradient(135deg,#312e81,#581c87);
padding:25px;
border-radius:15px;
border:1px solid #8b5cf6;
margin:15px 0;
">
<h2 style="color:white;">Welcome to your AI workspace 🚀</h2>
<p style="color:#e0e7ff;">
Analyze code, detect bugs and improve programming quality
with intelligent AI assistance.
</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# Development Overview
st.subheader("📊 Your Development Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Reviews", total_reviews)

with col2:
    st.metric("Bug Detection Reviews", bugs_detected)

with col3:
    st.metric("Optimization Reviews", optimizations)

st.divider()

# Platform Features
st.subheader("🚀 What can you do?")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#211c4a,#172554);
    padding:25px;border-radius:15px;border:1px solid #7c3aed;
    margin-bottom:15px;">
    <h3 style="color:#c4b5fd;">📝 Code Review</h3>
    <p style="color:white;">Analyse your source code with AI.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:linear-gradient(135deg,#211c4a,#172554);
    padding:25px;border-radius:15px;border:1px solid #7c3aed;
    margin-bottom:15px;">
    <h3 style="color:#c4b5fd;">🐞 Bug Detection</h3>
    <p style="color:white;">Identify programming errors and issues.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#211c4a,#172554);
    padding:25px;border-radius:15px;border:1px solid #2563eb;
    margin-bottom:15px;">
    <h3 style="color:#c4b5fd;">⚡ Code Optimization</h3>
    <p style="color:white;">Improve code performance and readability.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:linear-gradient(135deg,#211c4a,#172554);
    padding:25px;border-radius:15px;border:1px solid #2563eb;
    margin-bottom:15px;">
    <h3 style="color:#c4b5fd;">📚 Review History</h3>
    <p style="color:white;">View your previous AI reviews.</p>
    </div>
    """, unsafe_allow_html=True)

st.success("Welcome! Select a page from the left sidebar.")

# Footer
st.divider()

st.markdown("""
<div style="text-align:center;
padding:20px;
background:linear-gradient(135deg,#211c4a,#172554);
border:1px solid #5145a5;
border-radius:12px;">

<h4 style="color:#c4b5fd;">
💻 AI Code Review Platform
</h4>

<p style="color:white;">
Smart Code Analysis | Bug Detection | Code Optimization
</p>

<p style="color:#94a3b8;font-size:13px;">
Developed as an Academic Project
</p>

</div>
""", unsafe_allow_html=True)

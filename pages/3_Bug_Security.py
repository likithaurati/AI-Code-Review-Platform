

import streamlit as st
from modules.bug_detector import detect_bugs
from utils.database import save_review

st.set_page_config(
    page_title="Bug Detection",
    page_icon="🐞",
    layout="wide"
)

st.title("🐞 Bug Detection & Security")
st.markdown(
    "<p style='color:#94a3b8;font-size:17px;'>"
    "Identify programming errors and security issues using AI analysis."
    "</p>",
    unsafe_allow_html=True
)
st.write("Find errors and security issues in your source code.")

st.divider()

language = st.selectbox(
    "Select Programming Language",
    ["Python", "Java", "C", "C++", "JavaScript"]
)

code = st.text_area(
    "Paste Your Code Here",
    height=300,
    placeholder="Enter your program here..."
)

if st.button("🔍 Detect Bugs"):
    if not code.strip():
        st.warning("Please enter your code first.")
    else:
        with st.spinner("AI is checking your code..."):
            result = detect_bugs(code, language)

            st.subheader("🐞 Bug Detection Report")
            st.markdown(result)

            if not result.startswith("AI Review Error:") and not result.startswith("Gemini API key not found"):
                save_review(language, code, result, "Bug Detection")
                st.success("Bug analysis completed and saved!")

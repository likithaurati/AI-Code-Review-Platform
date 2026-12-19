
import streamlit as st
from modules.ai_review import review_code
from utils.database import save_review

st.set_page_config(
    page_title="Code Review",
    page_icon="📝",
    layout="wide"
)

st.title("📝 AI Code Review")
st.markdown(
    "<p style='color:#94a3b8;font-size:17px;'>"
    "Analyze your source code and receive intelligent AI feedback."
    "</p>",
    unsafe_allow_html=True
)
st.write("Get intelligent feedback on your source code.")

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

if st.button("🚀 Review My Code"):
    if not code.strip():
        st.warning("Please enter your code first.")
    else:
        with st.spinner("AI is reviewing your code..."):
            result = review_code(code, language)

            st.subheader("📋 AI Review Result")
            st.markdown(result)

            if not result.startswith("AI Review Error:") and not result.startswith("Gemini API key not found"):
                save_review(language, code, result, "Code Review")
                st.success("Review completed and saved!")

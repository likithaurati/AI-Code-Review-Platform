

import streamlit as st
from modules.code_optimizer import optimize_code
from utils.database import save_review

st.set_page_config(
    page_title="Code Optimization",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Code Optimization")
st.write("Improve your code quality, readability and performance.")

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

if st.button("⚡ Optimize My Code"):
    if not code.strip():
        st.warning("Please enter your code first.")
    else:
        with st.spinner("AI is optimizing your code..."):
            result = optimize_code(code, language)

            st.subheader("✨ Optimization Result")
            st.markdown(
    "<p style='color:#94a3b8;font-size:17px;'>"
    "Improve code performance, readability and efficiency with AI."
    "</p>",
    unsafe_allow_html=True
)
            st.markdown(result)

            if not result.startswith("AI Review Error:") and not result.startswith("Gemini API key not found"):
                save_review(language, code, result, "Optimization")
                st.success("Optimization result saved successfully!")

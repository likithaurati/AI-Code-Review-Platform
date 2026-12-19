

import streamlit as st
import pandas as pd
from utils.database import get_reviews

st.set_page_config(
    page_title="Review History",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Review History")
st.markdown(
    "<p style='color:#94a3b8;font-size:17px;'>"
    "Track and view all your previous AI code analysis reports."
    "</p>",
    unsafe_allow_html=True
)
st.write("View all your previous AI code reviews.")

st.divider()

reviews = get_reviews()

if reviews:
    df = pd.DataFrame(
        reviews,
        columns=[
            "ID",
            "Language",
            "Code",
            "Review",
            "Review Type",
            "Created At"
        ]
    )

    st.metric("Total Reviews", len(df))

    st.dataframe(
        df[["ID", "Language", "Review Type", "Created At"]],
        use_container_width=True
    )

    st.subheader("Review Details")

    for _, review in df.iterrows():
        with st.expander(
            f"{review['Review Type']} - {review['Language']} - #{review['ID']}"
        ):
            st.write("**Submitted Code:**")
            st.code(review["Code"], language="text")

            st.write("**AI Result:**")
            st.markdown(review["Review"])

            st.caption(f"Date: {review['Created At']}")

else:
    st.info("No review history available yet.")
    st.write("Complete a code review to see your history here.")

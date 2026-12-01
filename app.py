
import streamlit as st

st.set_page_config(
    page_title="ReviewGuard AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ ReviewGuard AI")
st.subheader("AI-Based Fake Product Review Detection System")

st.write(
    "Analyze product reviews and identify potentially "
    "fake or genuine customer feedback."
)

st.divider()

tab1, tab2, tab3 = st.tabs([
    "Manual Review Analysis",
    "Product URL Analysis",
    "About System"
])

with tab1:
    st.header("Check a Product Review")

    review = st.text_area(
        "Paste your product review below:",
        placeholder="Enter your product review here..."
    )

    if st.button("Analyze Review"):
        if review.strip():
            st.info(
                "Your review has been received. "
                "The AI detection model will be connected "
                "in the next development stage."
            )
        else:
            st.warning("Please enter a product review.")

with tab2:
    st.header("Analyze Product Reviews Using URL")

    url = st.text_input(
        "Enter the product URL:",
        placeholder="https://example.com/product"
    )

    if st.button("Analyze Product URL"):
        if url.strip():
            if url.startswith(("https://", "http://")):
                st.info(
                    "Product URL received. "
                    "Review extraction will be connected "
                    "in the next development stage."
                )
            else:
                st.error("Please enter a valid URL.")
        else:
            st.warning("Please enter a product URL.")

with tab3:
    st.header("About ReviewGuard AI")

    st.write(
        "ReviewGuard AI is a project designed to detect "
        "potentially fake product reviews using "
        "Artificial Intelligence and Machine Learning."
    )

    st.write("Main objectives:")
    st.write("- Detect suspicious product reviews.")
    st.write("- Identify genuine customer feedback.")
    st.write("- Analyze product reviews from URLs.")
    st.write("- Help consumers make informed decisions.")

st.divider()

st.caption(
    "ReviewGuard AI | Final Year Computer Science Project"
)

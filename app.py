    
  
import streamlit as st
import joblib
from pathlib import Path

# Website configuration
st.set_page_config(
    page_title="ReviewGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# Load the trained AI model
MODEL_PATH = Path(__file__).parent / "fake_review_model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

st.title("🛡️ ReviewGuard AI")

st.subheader(
    "AI-Based Fake Product Review Detection System"
)

st.write(
    "Analyze product reviews using Machine Learning "
    "to identify computer-generated and original reviews."
)

st.divider()

# Check and load model
try:
    model = load_model()
    st.success("AI Detection Model Loaded Successfully!")
except Exception as e:
    st.error("Unable to load the AI model.")
    st.error(str(e))
    st.stop()

# Website tabs
tab1, tab2, tab3 = st.tabs([
    "Manual Review Analysis",
    "Product URL Analysis",
    "About System"
])

# TAB 1: Manual Review Analysis
with tab1:
    st.header("Check a Product Review")

    review = st.text_area(
        "Paste your product review below:",
        placeholder="Enter your product review here..."
    )

    if st.button("Analyze Review"):
        if review.strip():

            prediction = model.predict([review])[0]

            probabilities = model.predict_proba([review])[0]

            confidence = max(probabilities) * 100

            st.subheader("AI Analysis Result")

            if prediction == 0:
                st.error(
                    "⚠️ Computer-Generated Review Detected"
                )
            else:
                st.success(
                    "✅ Original Review Detected"
                )

            st.metric(
                "Model Confidence",
                f"{confidence:.2f}%"
            )

            st.progress(float(confidence / 100))

            st.caption(
                "Confidence represents the model's predicted "
                "class probability, not a guarantee of correctness."
            )

        else:
            st.warning("Please enter a product review.")

# TAB 2: Product URL Analysis
with tab2:
    st.header("Product URL Analysis")

    st.write(
        "Product URL review extraction is not yet implemented. "
        "For now, copy a review from a product page and paste "
        "it into the Manual Review Analysis tab."
    )

# TAB 3: About System
with tab3:
    st.header("About ReviewGuard AI")

    st.write(
        "ReviewGuard AI is an AI-based system designed "
        "to classify product reviews as computer-generated "
        "or original using Machine Learning."
    )

    st.write("Main objectives:")

    st.write("- Detect computer-generated product reviews.")
    st.write("- Identify original product reviews.")
    st.write("- Help consumers evaluate product feedback.")
    st.write("- Support informed purchasing decisions.")

    st.info(
        "Research limitation: The model distinguishes "
        "computer-generated and original reviews based on "
        "its training dataset. It cannot prove whether a "
        "review is a paid or otherwise fraudulent review."
    )

st.divider()

st.caption(
    "ReviewGuard AI | Final Year Computer Science Project"
)

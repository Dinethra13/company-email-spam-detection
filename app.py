import html
import re
from pathlib import Path

import joblib
import streamlit as st

st.set_page_config(
    page_title="Company Email Spam Detection",
    page_icon="📧"
)

@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "spam_model.joblib"
    return joblib.load(model_path)

bundle = load_model()
vectorizer = bundle["vectorizer"]
model = bundle["model"]

def clean_email(text):
    # Keep cleaning identical to the training notebook.
    text = html.unescape(str(text)).lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(
        r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b",
        " ",
        text
    )
    text = re.sub(r"\d+", " ", text)
    return re.sub(r"\s+", " ", text).strip()

st.title("📧 Company Email Spam Detection")
st.write("Enter an email subject and message to check its predicted class.")
st.caption("Student prototype. Use example text, not confidential emails.")

with st.form("email_form"):
    subject = st.text_input("Email subject", max_chars=500)
    body = st.text_area("Email body", height=200, max_chars=20000)
    submitted = st.form_submit_button("Check email")

if submitted:
    combined = f"{subject} {body}".strip()

    if not combined:
        st.warning("Please enter an email subject or message.")
    else:
        cleaned = clean_email(combined)

        if not cleaned:
            st.warning("No usable text remains. Please enter a message.")
        else:
            features = vectorizer.transform([cleaned])

            if features.nnz == 0:
                st.warning(
                    "Unable to classify: no recognized words or phrases."
                )
            else:
                prediction = int(model.predict(features)[0])

                if prediction == 1:
                    st.error("Predicted class: Spam")
                    st.write("Review this email carefully.")
                else:
                    st.success("Predicted class: Legitimate")
                    st.write(
                        "This prediction does not guarantee that "
                        "the email or its links are safe."
                    )

with st.expander("About this project"):
    st.write(
        "This prototype uses TF-IDF text features and "
        "Multinomial Naive Bayes."
    )
    st.write(
        "The model achieved 100% accuracy on 11,251 held-out "
        "dataset emails. Repeated templates and dataset patterns "
        "limit how well this result represents real company email."
    )

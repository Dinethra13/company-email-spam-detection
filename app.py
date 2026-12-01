import html
import re
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="MailGuard AI | Email Security",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# CUSTOM STYLING
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 0%, rgba(45, 112, 190, 0.10), transparent 28%),
            radial-gradient(circle at 100% 8%, rgba(22, 163, 139, 0.08), transparent 25%),
            #f5f7fb;
    }

    [data-testid="stSidebar"] {
        background: #101b2d;
    }
    [data-testid="stSidebar"] * {
        color: #e8eef8;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 8px 0 22px 0;
    }
    .brand-icon {
        width: 42px;
        height: 42px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 13px;
        background: linear-gradient(135deg, #20b99a, #2583d8);
        font-size: 22px;
    }
    .brand-name {
        font-family: 'Manrope', sans-serif;
        font-size: 20px;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: white;
    }
    .brand-sub {
        color: #9eacc2;
        font-size: 11px;
        margin-top: -2px;
    }

    .hero {
        padding: 28px 30px;
        border-radius: 22px;
        color: white;
        background: linear-gradient(120deg, #14243c 0%, #1b4162 62%, #176b70 100%);
        box-shadow: 0 14px 35px rgba(19, 43, 71, 0.14);
        margin-bottom: 22px;
    }
    .hero-kicker {
        color: #8ee3d0;
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.4px;
    }
    .hero h1 {
        color: white;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(27px, 4vw, 39px);
        font-weight: 800;
        letter-spacing: -1.2px;
        margin: 8px 0;
    }
    .hero p {
        color: #d2dfed;
        font-size: 15px;
        margin: 0;
        max-width: 680px;
    }

    .section-heading {
        color: #15243a;
        font-family: 'Manrope', sans-serif;
        font-size: 21px;
        font-weight: 800;
        letter-spacing: -0.4px;
        margin: 4px 0 5px 0;
    }
    .muted {
        color: #68778c;
        font-size: 13px;
    }

    div[data-testid="stForm"] {
        background: white;
        border: 1px solid #e6ebf2;
        border-radius: 18px;
        padding: 22px;
        box-shadow: 0 8px 25px rgba(25, 45, 75, 0.045);
    }

    .result-spam {
        border: 1px solid #fecaca;
        background: #fff1f2;
        border-radius: 18px;
        padding: 20px 22px;
    }
    .result-legit {
        border: 1px solid #a7f3d0;
        background: #ecfdf5;
        border-radius: 18px;
        padding: 20px 22px;
    }
    .result-title {
        font-family: 'Manrope', sans-serif;
        font-size: 22px;
        font-weight: 800;
        margin: 0 0 5px 0;
    }
    .result-copy {
        color: #455468;
        font-size: 14px;
        margin: 0;
    }

    .info-card {
        background: white;
        border: 1px solid #e6ebf2;
        border-radius: 16px;
        padding: 17px;
        min-height: 118px;
        box-shadow: 0 6px 20px rgba(25, 45, 75, 0.035);
    }
    .info-card .icon {
        font-size: 21px;
        margin-bottom: 8px;
    }
    .info-card .title {
        color: #1b2a40;
        font-weight: 700;
        font-size: 14px;
    }
    .info-card .desc {
        color: #728096;
        font-size: 12px;
        margin-top: 4px;
    }

    .footer {
        color: #8290a3;
        font-size: 11px;
        text-align: center;
        padding: 25px 0 10px 0;
    }

    .stButton > button, .stFormSubmitButton > button {
        border-radius: 10px;
        font-weight: 700;
        min-height: 43px;
    }
    .stTextInput input, .stTextArea textarea {
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# LOAD THE EXISTING TRAINED MODEL
# ---------------------------------------------------------
@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "spam_model.joblib"
    if not model_path.exists():
        raise FileNotFoundError(
            "spam_model.joblib was not found. Place it in the same folder as app.py."
        )
    return joblib.load(model_path)


# Keep the same text-cleaning process used during model training.
def clean_email(text):
    text = html.unescape(str(text)).lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(
        r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b",
        " ",
        text,
    )
    text = re.sub(r"\d+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-icon">🛡️</div>
            <div>
                <div class="brand-name">MailGuard AI</div>
                <div class="brand-sub">EMAIL CLASSIFICATION SYSTEM</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    page = st.radio(
        "NAVIGATION",
        ["Email Analyzer", "Analysis History", "About the Project"],
        label_visibility="visible",
    )

    st.markdown("---")
    st.markdown("**SYSTEM STATUS**")
    st.success("Application interface ready")
    st.caption("Powered by TF-IDF and Multinomial Naive Bayes")
    st.markdown("---")
    st.caption("Academic machine learning prototype")


# ---------------------------------------------------------
# MAIN HEADER
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="hero-kicker">AI-powered email protection</div>
        <h1>Understand your email.<br>Detect unwanted messages.</h1>
        <p>Analyze email subject lines and message content with your trained machine learning model.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# EMAIL ANALYZER
# ---------------------------------------------------------
if page == "Email Analyzer":
    left, right = st.columns([1.55, 1], gap="large")

    with left:
        st.markdown('<div class="section-heading">✉️ Email analyzer</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="muted">Enter the subject and body below, then run the classification.</div>',
            unsafe_allow_html=True,
        )
        st.write("")

        with st.form("email_form", clear_on_submit=False):
            subject = st.text_input(
                "Email subject",
                max_chars=500,
                placeholder="e.g. Your account statement is ready",
            )
            body = st.text_area(
                "Email message",
                height=230,
                max_chars=20000,
                placeholder="Paste or type the email message here...",
            )
            submitted = st.form_submit_button(
                "🔍  Analyze email",
                use_container_width=True,
                type="primary",
            )

        st.caption(
            "Privacy note: use sample or non-confidential text for this academic prototype."
        )

    with right:
        st.markdown('<div class="section-heading">How it works</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <div class="info-card">
                <div class="icon">🧹</div>
                <div class="title">1. Text preprocessing</div>
                <div class="desc">The subject and message are cleaned using the same process as model training.</div>
            </div>
            <br>
            <div class="info-card">
                <div class="icon">🔢</div>
                <div class="title">2. TF-IDF vectorization</div>
                <div class="desc">The cleaned text is converted into numerical features.</div>
            </div>
            <br>
            <div class="info-card">
                <div class="icon">🧠</div>
                <div class="title">3. Machine learning prediction</div>
                <div class="desc">The trained Naive Bayes model predicts the email category.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if submitted:
        combined = f"{subject} {body}".strip()

        if not combined:
            st.warning("Please enter an email subject or message.")
            st.session_state.last_result = None
        else:
            cleaned = clean_email(combined)

            if not cleaned:
                st.warning("No usable text remains. Please enter a message.")
                st.session_state.last_result = None
            else:
                try:
                    bundle = load_model()
                    vectorizer = bundle["vectorizer"]
                    model = bundle["model"]
                    features = vectorizer.transform([cleaned])

                    if features.nnz == 0:
                        st.warning(
                            "The model could not identify any recognized words or phrases. Try entering more email text."
                        )
                        st.session_state.last_result = None
                    else:
                        prediction = int(model.predict(features)[0])
                        label = "Spam" if prediction == 1 else "Legitimate"
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                        result = {
                            "time": timestamp,
                            "subject": subject.strip() or "(No subject)",
                            "prediction": label,
                            "message": combined,
                        }
                        st.session_state.last_result = result
                        st.session_state.history.insert(0, result)

                except FileNotFoundError as error:
                    st.error(str(error))
                except Exception as error:
                    st.error(f"Unable to analyze this email: {error}")

    if st.session_state.last_result:
        result = st.session_state.last_result
        st.write("")
        st.markdown('<div class="section-heading">Classification result</div>', unsafe_allow_html=True)

        if result["prediction"] == "Spam":
            st.markdown(
                """
                <div class="result-spam">
                    <div class="result-title">🚨 Spam email detected</div>
                    <p class="result-copy">The model classified this message as spam. Review the sender and message carefully. Avoid opening unexpected attachments or links.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="result-legit">
                    <div class="result-title">✅ Predicted as legitimate</div>
                    <p class="result-copy">The model classified this message as legitimate. This prediction does not guarantee that the sender, email, or links are safe.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.caption(
            f"Analyzed at {result['time']} · Prediction: {result['prediction']}"
        )


# ---------------------------------------------------------
# ANALYSIS HISTORY
# ---------------------------------------------------------
elif page == "Analysis History":
    st.markdown('<div class="section-heading">📊 Analysis history</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="muted">Email predictions made during this browser session.</div>',
        unsafe_allow_html=True,
    )
    st.write("")

    history = st.session_state.history

    if history:
        spam_count = sum(item["prediction"] == "Spam" for item in history)
        legitimate_count = len(history) - spam_count

        metric1, metric2, metric3 = st.columns(3)
        metric1.metric("Emails analyzed", len(history))
        metric2.metric("Predicted spam", spam_count)
        metric3.metric("Predicted legitimate", legitimate_count)

        st.write("")
        history_df = pd.DataFrame(
            [
                {
                    "Date & time": item["time"],
                    "Subject": item["subject"],
                    "Prediction": item["prediction"],
                }
                for item in history
            ]
        )
        st.dataframe(history_df, use_container_width=True, hide_index=True)

        csv_data = history_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download history as CSV",
            data=csv_data,
            file_name="email_analysis_history.csv",
            mime="text/csv",
        )

        if st.button("Clear session history"):
            st.session_state.history = []
            st.session_state.last_result = None
            st.rerun()
    else:
        st.info("No emails have been analyzed in this session yet. Open Email Analyzer to try a sample.")


# ---------------------------------------------------------
# ABOUT THE PROJECT
# ---------------------------------------------------------
elif page == "About the Project":
    st.markdown('<div class="section-heading">About this project</div>', unsafe_allow_html=True)
    st.markdown(
        """
        This application is an academic machine learning prototype that classifies email
        text into two categories: **Spam** and **Legitimate**.

        ### Machine learning workflow
        1. Email subject and body are combined.
        2. Text preprocessing removes URLs, email addresses and numbers, and normalizes text.
        3. TF-IDF converts the cleaned text into numerical features.
        4. A trained Multinomial Naive Bayes model predicts the class.

        ### Technologies used
        - Python
        - Streamlit
        - Pandas
        - Scikit-learn
        - TF-IDF Vectorization
        - Multinomial Naive Bayes

        ### Model evaluation
        The project evaluation recorded **100% accuracy on 11,251 held-out dataset emails**.
        This is a result on the project dataset, not a guarantee of real-world performance.
        Repeated templates and dataset patterns may affect how well the model generalizes
        to new company emails.
        """
    )

    st.info(
        "A legitimate prediction does not verify the sender or guarantee that an email or its links are safe."
    )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.markdown(
    """
    <div class="footer">
        MailGuard AI · Company Email Spam Detection · Machine Learning Project
    </div>
    """,
    unsafe_allow_html=True,
)

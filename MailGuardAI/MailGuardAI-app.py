import streamlit as st
import joblib
import re
import nltk
import os

from pathlib import Path
from datetime import datetime
from nltk.corpus import stopwords

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "spam_classifier.pkl"
VECTORIZER_PATH = BASE_DIR / "models" / "tfidf_vectorizer.pkl"

nltk.download("stopwords", quiet=True)
stop_words = set(stopwords.words("english"))

model = joblib.load(MODEL_PATH)
tfidf = joblib.load(VECTORIZER_PATH)

st.set_page_config(
    page_title="MailGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'http\S+|www\S+', ' ', text)
    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return ' '.join(words)


if "history" not in st.session_state:
    st.session_state.history = []

if "total_analyzed" not in st.session_state:
    st.session_state.total_analyzed = 0


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #0B1120;
    color: #E5E7EB;
}

[data-testid="stSidebar"] {
    background-color: #111B2E;
    border-right: 1px solid #24344D;
}

[data-testid="stSidebar"] p {
    color: #AAB8CC;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #F8FAFC;
    margin-bottom: 5px;
}

.subtitle {
    color: #94A3B8;
    font-size: 15px;
    margin-bottom: 30px;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #38BDF8;
    padding: 10px 0 25px 0;
}

.metric-card {
    background: linear-gradient(135deg, #17243A, #111B2E);
    border: 1px solid #263A55;
    border-radius: 14px;
    padding: 22px;
    min-height: 120px;
}

.metric-label {
    color: #94A3B8;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #F8FAFC;
    font-size: 29px;
    font-weight: 800;
    margin-top: 10px;
}

.section-card {
    background-color: #111B2E;
    border: 1px solid #263A55;
    border-radius: 16px;
    padding: 25px;
    margin-top: 15px;
}

.result-spam {
    background: rgba(239, 68, 68, 0.10);
    border: 1px solid #EF4444;
    border-radius: 15px;
    padding: 25px;
    text-align: center;
}

.result-ham {
    background: rgba(34, 197, 94, 0.10);
    border: 1px solid #22C55E;
    border-radius: 15px;
    padding: 25px;
    text-align: center;
}

.result-title {
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 8px;
}

.result-description {
    color: #CBD5E1;
    font-size: 14px;
}

.info-card {
    background: #17243A;
    border: 1px solid #263A55;
    border-radius: 12px;
    padding: 18px;
    text-align: center;
}

.info-number {
    font-size: 24px;
    font-weight: 800;
    color: #38BDF8;
}

.info-label {
    font-size: 12px;
    color: #94A3B8;
}

div.stButton > button {
    background: linear-gradient(90deg, #0284C7, #06B6D4);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: 700;
    width: 100%;
    min-height: 48px;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #0369A1, #0891B2);
    color: white;
    border: none;
}

textarea {
    background-color: #17243A !important;
    color: white !important;
    border-radius: 10px !important;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

.footer {
    text-align: center;
    color: #64748B;
    font-size: 12px;
    padding: 35px 0 10px 0;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.markdown('<div class="brand">🛡️ MailGuard AI</div>', unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Email Analyzer", "Analysis History", "About Project"]
    )

    st.markdown("---")

    st.markdown("### SYSTEM STATUS")
    st.success("AI Model Online")

    st.markdown("""
    <div style="color:#64748B;font-size:12px;margin-top:30px;">
    MAILGUARD AI<br>
    Intelligent Email Security<br>
    Version 1.0
    </div>
    """, unsafe_allow_html=True)


if page == "Dashboard":

    st.markdown('<div class="main-title">Security Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Welcome to your intelligent email protection system.</div>', unsafe_allow_html=True)

    total = st.session_state.total_analyzed
    spam_count = sum(1 for item in st.session_state.history if item["result"] == "Spam")
    ham_count = sum(1 for item in st.session_state.history if item["result"] == "Ham")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TOTAL EMAILS ANALYZED</div>
            <div class="metric-value">{total}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">SPAM DETECTED</div>
            <div class="metric-value" style="color:#F87171;">{spam_count}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">LEGITIMATE EMAILS</div>
            <div class="metric-value" style="color:#4ADE80;">{ham_count}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## System Overview")

    st.markdown("""
    <div class="section-card">
        <h3>🛡️ Intelligent Email Protection</h3>
        <p style="color:#94A3B8;line-height:1.8;">
        MailGuard AI uses Natural Language Processing and Machine Learning
        to analyze email content and identify unwanted spam messages.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Machine Learning Model")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <div class="info-number">Random Forest</div>
            <div class="info-label">Selected Classification Model</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <div class="info-number">98.77%</div>
            <div class="info-label">Test Accuracy</div>
        </div>
        """, unsafe_allow_html=True)


elif page == "Email Analyzer":

    st.markdown('<div class="main-title">Email Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Analyze email content and detect potential spam messages.</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
        <h3>📩 Email Content Analysis</h3>
        <p style="color:#94A3B8;">
        Paste your email message below. Our AI model will analyze its content
        and classify it as Spam or Ham.
        </p>
    </div>
    """, unsafe_allow_html=True)

    email_text = st.text_area(
        "Email Message",
        height=250,
        placeholder="Paste your email content here..."
    )

    if st.button("🔍 Analyze Email"):

        if not email_text.strip():
            st.warning("Please enter an email message.")

        else:
            cleaned_email = clean_text(email_text)

            if not cleaned_email:
                st.warning("The email does not contain enough text to analyze.")

            else:
                email_vector = tfidf.transform([cleaned_email])

                prediction = model.predict(email_vector)[0]
                probabilities = model.predict_proba(email_vector)[0]
                confidence = probabilities[int(prediction)] * 100

                result = "Spam" if prediction == 1 else "Ham"

                st.session_state.total_analyzed += 1

                st.session_state.history.insert(0, {
                    "result": result,
                    "confidence": round(confidence, 2),
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "email": email_text[:100]
                })

                if prediction == 1:
                    st.markdown(f"""
                    <div class="result-spam">
                        <div class="result-title" style="color:#F87171;">
                        ⚠️ Spam Email Detected
                        </div>
                        <div class="result-description">
                        This email has been classified as unwanted or suspicious.
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                else:
                    st.markdown(f"""
                    <div class="result-ham">
                        <div class="result-title" style="color:#4ADE80;">
                        ✅ Legitimate Email
                        </div>
                        <div class="result-description">
                        This email has been classified as a legitimate message.
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown("### Prediction Confidence")

                st.progress(int(confidence))

                st.markdown(
                    f"**{confidence:.2f}% confidence for the predicted class**"
                )

                st.caption("Confidence is the model's estimated probability, not a guarantee that the classification is correct.")


elif page == "Analysis History":

    st.markdown('<div class="main-title">Analysis History</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Review previously analyzed email messages during this session.</div>', unsafe_allow_html=True)

    if st.session_state.history:

        for item in st.session_state.history:

            color = "#F87171" if item["result"] == "Spam" else "#4ADE80"

            st.markdown(f"""
            <div class="section-card">
                <div style="display:flex;justify-content:space-between;">
                    <b style="color:{color};">{item["result"]}</b>
                    <span style="color:#94A3B8;">{item["date"]}</span>
                </div>
                <p style="color:#CBD5E1;">{item["email"]}</p>
                <span style="color:#38BDF8;">Confidence: {item["confidence"]}%</span>
            </div>
            """, unsafe_allow_html=True)

        if st.button("Clear History"):
            st.session_state.history = []
            st.session_state.total_analyzed = 0
            st.rerun()

    else:
        st.info("No emails have been analyzed yet.")


elif page == "About Project":

    st.title("📩 About MailGuard AI")
    st.caption("Intelligent Email Spam Detection System")

    st.divider()

    # Project Overview
    with st.container(border=True):

        st.subheader("📌 Project Overview")

        st.write(
            "MailGuard AI is an intelligent email classification "
            "system that uses Natural Language Processing and "
            "Machine Learning to identify spam and legitimate emails."
        )

        st.subheader("🎯 Project Objectives")

        st.markdown("""
        - 📧 Email Spam Detection
        - 🧠 Natural Language Processing
        - 🔍 TF-IDF Text Feature Extraction
        - 📊 Machine Learning Model Evaluation
        """)

        st.subheader("🛠️ Technologies")

        st.markdown("""
        - Python
        - Streamlit
        - Scikit-learn
        - Pandas and NumPy
        - NLTK
        - TF-IDF
        - Matplotlib and Seaborn
        """)

    # Model Performance
    with st.container(border=True):

        st.subheader("📊 Model Performance")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Accuracy", "98.77%")

        with col2:
            st.metric("Selected Model", "Random Forest")

        st.caption(
            "Performance evaluated on the test dataset."
        )

    # Project Developer
    with st.container(border=True):

        st.subheader("👨‍💻 Project Developer")

        photo_col, info_col = st.columns([1, 2])

        with photo_col:
            st.image(
                "developer_profile.jpg",
                width=200
            )

        with info_col:

            st.markdown(
                "<h2 style='color:#38BDF8;'>Omar Mubarak</h2>",
                unsafe_allow_html=True
            )

            st.write("🎓 Second-Year Student")
            st.write("🏛️ Faculty of Computer and Information Sciences")
            st.write("📍 Ain Shams University")

            st.write("🤖 Aspiring AI Engineer")
            st.write("🧠 Machine Learning Enthusiast")

            st.write("🇾🇪 Yemeni | Based in Egypt")

        st.divider()

        social1, social2 = st.columns(2)

        with social1:
            st.link_button(
                "GitHub",
                "https://github.com/OmarMubarak06",
                icon=":material/code:",
                use_container_width=True
            )

        with social2:
            st.link_button(
                "LinkedIn",
                "https://www.linkedin.com/in/omar-mubarak-558280384/",
                icon=":material/work:",
                use_container_width=True
            )

    st.divider()

    st.caption("MailGuard AI © 2026 | Developed by Omar Mubarak")
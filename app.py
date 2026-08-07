import streamlit as st
import pickle
import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
import nltk

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
# -----------------------------
# Download NLTK Resources
# -----------------------------
nltk.download("punkt")
nltk.download("stopwords")

# -----------------------------
# Load Model
# -----------------------------
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

# -----------------------------
# Preprocessing
# -----------------------------
ps = PorterStemmer()
stop_words = set(stopwords.words("english"))

def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    words = word_tokenize(text)
    words = [w for w in words if w not in stop_words]
    words = [ps.stem(w) for w in words]
    return " ".join(words)

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Spam Mail Detector",
    page_icon="📧",
    layout="centered"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main{
    background-color:#f5f7fb;
}

.title{
    font-size:42px;
    font-weight:bold;
    text-align:center;
    color:white;
    padding:20px;
    border-radius:15px;
    background:linear-gradient(90deg,#4f46e5,#7c3aed);
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
    margin-bottom:25px;
}

.stTextArea textarea{
    border-radius:12px;
    font-size:16px;
}

.stButton>button{
    width:100%;
    height:55px;
    font-size:20px;
    border-radius:12px;
    border:none;
    color:white;
    background:linear-gradient(90deg,#2563eb,#7c3aed);
}

.stButton>button:hover{
    background:linear-gradient(90deg,#1d4ed8,#6d28d9);
}

.result{
    text-align:center;
    font-size:24px;
    font-weight:bold;
    padding:20px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📌 About")

st.sidebar.info(
"""
This project uses:

✅ Logistic Regression

✅ TF-IDF Vectorizer

✅ NLP Preprocessing

Built with ❤️ using Streamlit.
"""
)

# -----------------------------
# Header
# -----------------------------
st.markdown(
'<div class="title">📧 Spam Mail Detector</div>',
unsafe_allow_html=True
)

st.markdown(
'<div class="subtitle">Detect whether an email is Spam or Not Spam using Machine Learning.</div>',
unsafe_allow_html=True
)

# -----------------------------
# Input
# -----------------------------
email = st.text_area(
    "✉️ Enter your email",
    height=220,
    placeholder="Paste your email here..."
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔍 Predict"):

    if email.strip() == "":
        st.warning("Please enter an email.")
    else:

        clean = preprocess(email)

        vector = vectorizer.transform([clean])

        prediction = model.predict(vector)[0]

        probability = model.predict_proba(vector)

        confidence = probability.max() * 100

        if prediction == 'spam':

            st.error("🚨 Spam Mail")

        else:

            st.success("✅ Not Spam")

        st.progress(int(confidence))

        st.write(f"### Confidence: {confidence:.2f}%")
import streamlit as st
import pickle
import numpy as np

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

st.markdown("""
    <style>
    body {
        background-color: #ffe6f2;
    }
    .main {
        background-color: #fff0f7 !important;
        padding: 20px;
        border-radius: 20px;
    }
    .title {
        color: #ff4da6;
        font-size: 40px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }
    .subtext {
        color: #ff66b3;
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }
    .result-box {
        background: white;
        padding: 20px;
        border-radius: 15px;
        border-left: 6px solid #ff4da6;
        font-size: 22px;
        font-weight: bold;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)


st.markdown('<div class="title">💗 Product Review Sentiment Analyzer</div>', unsafe_allow_html=True)

review = st.text_area("Write a product review here:", height=150)

btn = st.button("Predict Sentiment <3")

if btn:
    if review.strip() == "":
        st.warning("Please write something first!")
    else:
        X_vec = vectorizer.transform([review])
        pred = model.predict(X_vec)[0]

        if pred == 1:
            text = "Positive 🥰"
            color = "#ff4da6"
        else:
            text = "Negative 😠"
            color = "#ff1a75"


        st.markdown(f"""
            <div class="result-box" style="border-left-color:{color}; color:#000000;">
                {text}
            </div>
        """, unsafe_allow_html=True)

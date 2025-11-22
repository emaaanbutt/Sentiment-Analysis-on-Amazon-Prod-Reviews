# Sentiment Analysis on Amazon Product Reviews

This is a **Streamlit app** for performing sentiment analysis on Amazon product reviews. The app allows users to input reviews and predicts whether the sentiment is **positive** or **negative**.

---

##   Try it out [here](https://sentiment-analysis-on-amazon-reviews.streamlit.app/)

## Features
- Predict sentiment of Amazon product reviews.
- User-friendly interface using Streamlit.
- Pre-trained model loaded from `model.pkl`.

---

## Dataset
The dataset used for training is available [here](https://www.kaggle.com/datasets/arhamrumi/amazon-product-reviews).  

> **Note:** The dataset is not included in this repo due to size limitations. You can download it from the above link.

---

## Installation
1. Clone this repository:
```bash
git clone https://github.com/emaaanbutt/Sentiment-Analysis-on-Amazon-Prod-Reviews.git
```
2. Navigate into the project directory:
```bash
cd Sentiment-Analysis-on-Amazon-Prod-Reviews
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```
2. Enter your review in the text box and see the predicted sentiment.

## Notes

- The pre-trained model model.pkl and vectorizer vectorizer.pkl are included in the repo.
- Make sure to have Python 3.8+ installed.
- Dataset is used externally due to GitHub file size limits.


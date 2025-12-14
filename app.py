import streamlit as st
import pickle

st.title("Twitter Sentiment Analysis")

@st.cache_resource
def load_artifacts():
    with open("Model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("Vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)
    return model, vectorizer

model, vectorizer = load_artifacts()

tweet = st.text_area("Enter Tweet")

if st.button("Analyze Sentiment"):
    if tweet.strip() == "":
        st.warning("Please enter text")
    else:
        try:
            # Convert text → 2D numeric features
            X = vectorizer.transform([tweet])

            prediction = model.predict(X)[0]

            sentiment = "Positive 😊" if prediction == 1 else "Negative 😠"
            st.success(f"Sentiment: {sentiment}")

        except Exception as e:
            st.error(f"Prediction error: {e}")

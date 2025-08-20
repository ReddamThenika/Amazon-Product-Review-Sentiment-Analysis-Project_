import streamlit as st
import joblib

# Load the trained model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Sentiment labels for binary classification
label_map = {
    0: "Negative",
    1: "Positive"
}

st.title("Sentiment Analysis of Amazon Reviews 💬")
st.write("Enter a product review to predict its sentiment.")

# Text area for user input
review = st.text_area("✍️ Your Review:")

if st.button("Predict Sentiment"):
    if review.strip():
        # Vectorize the review and predict the sentiment
        vect = vectorizer.transform([review])
        prediction = model.predict(vect)[0]

        # Get the sentiment label
        sentiment_label = label_map.get(prediction, "Unknown")

        # Display the prediction
        if sentiment_label == "Positive":
            st.success(f"✅ Predicted Sentiment: **{sentiment_label}**")
        else:
            st.error(f"❌ Predicted Sentiment: **{sentiment_label}**")
    else:
        st.warning("Please enter a review first.")
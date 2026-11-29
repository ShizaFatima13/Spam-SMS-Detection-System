import streamlit as st
import os
import pickle

from database import DatabaseManager


st.set_page_config(
    page_title="Spam Detector",
    page_icon="📩",
    layout="wide"
)


if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


st.title("📩 SMS Spam Detector")

st.write(
    "Enter an SMS message to check whether it is Spam or Ham."
)

st.markdown("---")


# Locate trained model files
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

model_path = os.path.join(BASE_DIR, "spam_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "vectorizer.pkl")


# Load model and vectorizer
with open(model_path, "rb") as file:
    model = pickle.load(file)

with open(vectorizer_path, "rb") as file:
    vectorizer = pickle.load(file)


# Initialize database
db = DatabaseManager()


# SMS input
message = st.text_area(
    "Enter your SMS message:",
    placeholder="Type your message here..."
)


if st.button("Check Message"):

    if message.strip() == "":
        st.warning("Please enter a message.")

    else:

        transformed_message = vectorizer.transform([message])

        prediction = model.predict(transformed_message)

        if prediction[0] == 1:
            result = "Spam"
            st.error("This message is classified as SPAM.")

        else:
            result = "Ham"
            st.success("This message is classified as HAM (Not Spam).")

        db.save_prediction(
            st.session_state.user["id"],
            message,
            result
        )
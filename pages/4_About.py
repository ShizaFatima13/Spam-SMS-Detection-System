
import streamlit as st


st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)


if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


st.title("ℹ️ About the Project")

st.markdown("---")


# Project Introduction
st.header("📩 Spam SMS Detection System")

st.write(
    """
    The Spam SMS Detection System is a machine learning
    application developed to identify unwanted and suspicious
    SMS messages.

    It analyzes the text of a message and classifies it into
    two categories: Spam or Ham (legitimate message).

    The system uses a trained Machine Learning model to make
    predictions and stores the results in a database.
    """
)


# Problem Statement
st.header("❓ Problem Statement")

st.write(
    """
    Mobile phone users frequently receive unwanted messages
    containing advertisements, fake offers, prizes, and
    suspicious links.

    Identifying these messages manually can be difficult.
    This project provides an automated way to distinguish
    spam messages from legitimate messages.
    """
)


# Project Objectives
st.header("🎯 Project Objectives")

st.write(
    """
    - Identify unwanted and suspicious SMS messages.
    - Classify messages as Spam or Ham.
    - Use Machine Learning for automatic prediction.
    - Maintain a history of previous predictions.
    - Provide a simple and user-friendly interface.
    - Protect user accounts through password hashing.
    """
)


# Machine Learning Information
st.header("🤖 Machine Learning Approach")

st.write(
    """
    This project uses the Multinomial Naive Bayes algorithm
    for text classification.

    TF-IDF (Term Frequency-Inverse Document Frequency)
    converts SMS messages into numerical features that
    the machine learning model can process.

    The trained model uses these features to predict
    whether a message is Spam or Ham.
    """
)


# Dataset Information
st.header("📂 Dataset Information")

st.write(
    """
    The system uses the SMS Spam Collection dataset,
    which contains examples of spam and legitimate SMS messages.

    The dataset is used to train and evaluate the
    machine learning model.
    """
)


# Technologies
st.header("💻 Technologies Used")

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
        **Programming and Interface**
        - Python
        - Streamlit
        - SQLite
        - Pandas
        - NumPy
        """
    )

with col2:
    st.markdown(
        """
        **Machine Learning and Visualization**
        - Scikit-learn
        - TF-IDF Vectorizer
        - Multinomial Naive Bayes
        - Matplotlib
        - Seaborn
        """
    )


# Working Process
st.header("⚙️ How the System Works")

st.write(
    """
    1. The user creates an account or logs in.
    2. The user enters an SMS message.
    3. TF-IDF converts the message into numerical features.
    4. The trained model analyzes the message.
    5. The system displays Spam or Ham as the result.
    6. The prediction is saved in the database.
    7. The user can view previous predictions in History.
    """
)


st.markdown("---")

st.caption(
    "Spam SMS Detection System | Machine Learning Academic Project"
)

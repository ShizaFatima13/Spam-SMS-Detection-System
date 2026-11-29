
import streamlit as st
import pandas as pd

from database import DatabaseManager


st.set_page_config(
    page_title="Home - Spam SMS Detection",
    page_icon="🏠",
    layout="wide"
)


if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


# Dashboard heading
st.title("🏠 Home Dashboard")

st.subheader(
    f"Welcome, {st.session_state.user['username']}! 👋"
)

st.caption(
    "Monitor your SMS classification activity and prediction results."
)

st.markdown("---")


# Fetch prediction statistics
db = DatabaseManager()
connection = db.connect()
cursor = connection.cursor()

user_id = st.session_state.user["id"]

cursor.execute(
    "SELECT COUNT(*) FROM predictions WHERE user_id = ?",
    (user_id,)
)
total_messages = cursor.fetchone()[0]

cursor.execute(
    "SELECT COUNT(*) FROM predictions WHERE user_id = ? AND result = ?",
    (user_id, "Spam")
)
spam_count = cursor.fetchone()[0]

cursor.execute(
    "SELECT COUNT(*) FROM predictions WHERE user_id = ? AND result = ?",
    (user_id, "Ham")
)
ham_count = cursor.fetchone()[0]

connection.close()


# Prediction statistics
st.subheader("📊 Prediction Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Messages",
    total_messages,
    help="Total SMS messages checked by your account."
)

col2.metric(
    "Spam Messages",
    spam_count,
    help="Messages classified as Spam."
)

col3.metric(
    "Ham Messages",
    ham_count,
    help="Messages classified as legitimate."
)


st.markdown("---")


# Prediction chart
st.subheader("📈 Spam vs Ham Analysis")

if total_messages > 0:

    chart_data = pd.DataFrame({
        "Category": ["Spam", "Ham"],
        "Messages": [spam_count, ham_count]
    })

    st.bar_chart(
        chart_data,
        x="Category",
        y="Messages"
    )

else:
    st.info(
        "No predictions available yet. "
        "Visit Spam Detector to check your first SMS!"
    )


st.markdown("---")


# Project features
st.subheader("✨ System Features")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.subheader("📩 Spam Detection")
        st.caption("Analyze SMS messages using a trained ML model.")

with col2:
    with st.container(border=True):
        st.subheader("📊 Prediction History")
        st.caption("Search and review your previous predictions.")

with col3:
    with st.container(border=True):
        st.subheader("🔐 Secure Login")
        st.caption("Access your account with hashed passwords.")


st.markdown("---")

st.info(
    "Use the navigation menu in the sidebar to explore the application."
)

st.caption("Spam SMS Detection System | Machine Learning Academic Project")

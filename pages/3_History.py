
import streamlit as st
import pandas as pd

from database import DatabaseManager


st.set_page_config(
    page_title="Prediction History",
    page_icon="📊",
    layout="wide"
)


if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


st.title("📊 Prediction History")

st.write(
    "View and search your previously checked SMS messages."
)

st.markdown("---")


# Fetch history from database
db = DatabaseManager()

connection = db.connect()
cursor = connection.cursor()

cursor.execute(
    """
    SELECT message, result, created_at
    FROM predictions
    WHERE user_id = ?
    ORDER BY id DESC
    """,
    (st.session_state.user["id"],)
)

history = cursor.fetchall()

connection.close()


if history:

    # Convert history into a DataFrame
    df = pd.DataFrame(
        history,
        columns=["Message", "Result", "Date & Time"]
    )

    st.subheader("Search and Filter")

    col1, col2 = st.columns(2)

    with col1:
        search_text = st.text_input(
            "🔍 Search SMS",
            placeholder="Enter a word or phrase..."
        )

    with col2:
        selected_filter = st.selectbox(
            "Filter by Result",
            ["All", "Spam", "Ham"]
        )

    # Apply search
    if search_text:
        df = df[
            df["Message"].str.contains(
                search_text,
                case=False,
                na=False
            )
        ]

    # Apply result filter
    if selected_filter != "All":
        df = df[
            df["Result"] == selected_filter
        ]

    st.markdown("---")

    st.subheader("Your SMS Records")

    st.write(f"Records found: {len(df)}")

    if not df.empty:

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No matching messages found.")

else:

    st.info(
        "No prediction history available yet. "
        "Start checking SMS messages!"
    )

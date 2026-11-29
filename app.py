
import streamlit as st

from database import DatabaseManager
from auth import AuthManager


# Page settings
st.set_page_config(
    page_title="Spam SMS Detection System",
    page_icon="📩",
    layout="centered"
)


# Custom styling
st.markdown("""
<style>
    .block-container {
        max-width: 850px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    h1 {
        text-align: center;
        color: #2563EB;
    }

    .subtitle {
        text-align: center;
        color: #777777;
        font-size: 17px;
        margin-bottom: 30px;
    }

    div.stButton > button,
    div.stFormSubmitButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
    }

    div[data-testid="stForm"] {
        border-radius: 12px;
        padding: 20px;
    }
</style>
""", unsafe_allow_html=True)


# Initialize database and authentication
db = DatabaseManager()
db.create_tables()

auth = AuthManager()


# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None


# Application heading
st.title("📩 Spam SMS Detection System")

st.markdown(
    '<p class="subtitle">Smart Machine Learning Based SMS Classification</p>',
    unsafe_allow_html=True
)

st.markdown("---")


# Login and Signup
if not st.session_state.logged_in:

    login_tab, signup_tab = st.tabs(
        ["Login", "Create Account"]
    )

    # Login section
    with login_tab:

        st.subheader("Welcome Back!")
        st.caption("Login to access your Spam SMS Detection Dashboard.")

        with st.form("login_form"):

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            login_button = st.form_submit_button("Login")

            if login_button:

                if not email or not password:
                    st.warning("Please enter your email and password.")

                else:
                    user = auth.login(email, password)

                    if user:
                        st.session_state.logged_in = True
                        st.session_state.user = user

                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error("Invalid email or password.")


    # Signup section
    with signup_tab:

        st.subheader("Create Your Account")
        st.caption("Register to start using the SMS detection system.")

        with st.form("signup_form"):

            username = st.text_input(
                "Username",
                placeholder="Choose a username"
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create a password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password"
            )

            signup_button = st.form_submit_button("Create Account")

            if signup_button:

                if not username or not email or not password:
                    st.warning("Please fill in all fields.")

                elif password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    success, message = auth.signup(
                        username,
                        email,
                        password
                    )

                    if success:
                        st.success(message)
                    else:
                        st.error(message)


# Dashboard after login
else:

    st.success(
        f"Welcome, {st.session_state.user['username']}!"
    )

    st.subheader("You are successfully logged in.")

    st.write(
        "Your SMS detection dashboard is ready."
    )

    st.markdown("---")

    st.info(
        "📩 Use the navigation menu to access Spam Detection, "
        "Prediction History, Home Dashboard, and About."
    )

    st.markdown("---")

    if st.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.user = None

        st.rerun()


# Footer
st.markdown("---")

st.caption(
    "Spam SMS Detection System | Machine Learning Academic Project"
)

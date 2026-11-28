import streamlit as st
import pandas as pd
import plotly.express as px
from database import init_db
from auth import create_user, verify_user

st.set_page_config(page_title="Student Performance Dashboard", page_icon="🎓", layout="wide")
init_db()

if "user" not in st.session_state:
    st.session_state.user = None

def show_auth():
    st.title("🎓 Student Performance Dashboard")
    st.write("Create an account or log in to explore the academic performance dashboard.")
    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        st.subheader("Login to your account")
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
        if submitted:
            if not username.strip() or not password:
                st.error("Please enter both username and password.")
            elif verify_user(username.strip(), password):
                st.session_state.user = username.strip()
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Incorrect username or password.")

    with signup_tab:
        st.subheader("Create a new account")
        with st.form("signup_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password", type="password")
            confirm_password = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Create Account", use_container_width=True)
        if submitted:
            if len(new_username.strip()) < 3:
                st.error("Username must contain at least 3 characters.")
            elif len(new_password) < 8:
                st.error("Password must contain at least 8 characters.")
            elif new_password != confirm_password:
                st.error("Passwords do not match.")
            elif create_user(new_username.strip(), new_password):
                st.success("Account created. You can now log in.")
            else:
                st.error("That username already exists. Please choose another.")

def show_dashboard():
    st.sidebar.title("Navigation")
    st.sidebar.write(f"Logged in as **{st.session_state.user}**")
    page = st.sidebar.radio("Go to", ["Dashboard", "Performance Estimator", "About Project"])
    if st.sidebar.button("Logout", use_container_width=True):
        st.session_state.user = None
        st.rerun()

    if page == "Dashboard":
        st.title("📊 Student Performance Dashboard")
        st.caption("Interactive sample dashboard — demonstration data only.")
        students = pd.DataFrame({
            "Student": ["Ali", "Sara", "Ahmed", "Ayesha", "Hamza", "Zara"],
            "Study Hours": [2, 5, 3, 6, 4, 7],
            "Attendance": [65, 92, 75, 96, 82, 98],
            "Previous Score": [55, 88, 68, 91, 78, 94],
            "Result": ["At Risk", "Good", "Average", "Good", "Average", "Good"]
        })
        c1, c2, c3 = st.columns(3)
        c1.metric("Sample Students", len(students))
        c2.metric("Average Attendance", f"{students['Attendance'].mean():.1f}%")
        c3.metric("Average Previous Score", f"{students['Previous Score'].mean():.1f}%")

        st.subheader("Sample student data")
        st.dataframe(students, use_container_width=True, hide_index=True)

        left, right = st.columns(2)
        with left:
            fig1 = px.bar(students, x="Student", y="Study Hours",
                          title="Study Hours by Student", color="Study Hours")
            st.plotly_chart(fig1, use_container_width=True)
        with right:
            fig2 = px.scatter(students, x="Attendance", y="Previous Score",
                              color="Result", hover_name="Student",
                              title="Attendance vs Previous Score")
            st.plotly_chart(fig2, use_container_width=True)

    elif page == "Performance Estimator":
        st.title("🔎 Student Performance Estimator")
        st.write("Enter sample details to view a simulated prediction.")
        with st.form("prediction_form"):
            name = st.text_input("Student name")
            study_hours = st.slider("Daily study hours", 0, 12, 4)
            attendance = st.slider("Attendance (%)", 0, 100, 75)
            previous_score = st.slider("Previous exam score (%)", 0, 100, 70)
            submitted = st.form_submit_button("Estimate Performance")
        if submitted:
            if not name.strip():
                st.error("Please enter the student name.")
            else:
                # Simple demonstration rule, not a trained machine-learning model.
                score = 0.30 * (study_hours / 12 * 100) + 0.35 * attendance + 0.35 * previous_score
                if score >= 75:
                    category = "Good"
                    st.success(f"{name}: Estimated category — {category}")
                elif score >= 55:
                    category = "Average"
                    st.info(f"{name}: Estimated category — {category}")
                else:
                    category = "At Risk"
                    st.warning(f"{name}: Estimated category — {category}")
                st.metric("Demonstration performance score", f"{score:.1f}/100")
                st.caption("This is a rule-based sample output, not a real ML prediction.")

    else:
        st.title("ℹ️ About Project")
        st.write("""
        **Project:** Student Performance Prediction Dashboard

        **Problem:** Identifying students who may need additional academic support.

        **ML task planned for the final project:** Classification (Good, Average, At Risk).

        **Dataset planned:** UCI Student Performance dataset.
        https://archive.ics.uci.edu/dataset/320/student+performance

        **Current assignment scope:** Initial interactive Streamlit dashboard,
        database-backed signup/login, sample visualizations, and simulated output.
        Model training is not included at this stage.
        """)

if st.session_state.user is None:
    show_auth()
else:
    show_dashboard()

import streamlit as st

st.set_page_config(page_title="Library Management System", page_icon="📚", layout="centered")


import time
from auth import validate_login, register_user, register_admin
from user_dashboard import user_dashboard
from admin_dashboard import admin_dashboard



def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("css.css")

def home_page():
    st.markdown("<div class='home-container'>", unsafe_allow_html=True)
    st.title("Welcome to the Library Management System (LMS)")

    st.markdown("""
        The Library Management System is designed to manage books, users, and borrowing systems. 
        Log in or Register to continue.
    """)
    
    st.markdown("""
        Our system allows you to manage your library effectively. Borrow books, manage your account, and much more.
        Choose an option below to get started.
    """)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        login_button = st.button("Login", key="login_button", help="Login to your account", use_container_width=True, type="primary")
    with col2:
        register_button = st.button("Register", key="register_button", help="Register a new account", use_container_width=True, type="secondary")
        
    if login_button:
        st.session_state['page'] = 'login'
        st.rerun()
    elif register_button:
        st.session_state['page'] = 'register'
        st.rerun()


def login_page():
    st.title("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    role = st.selectbox("Select your Role", ["Student", "Faculty", "Admin"])

    if st.button("Login"):
        user = validate_login(email, password, role)
        if user:
            user_id, user_name, user_role = user
            st.session_state['email'] = email
            st.session_state['user_name'] = user_name
            st.session_state['role'] = user_role
            st.session_state['logged_in'] = True
            st.session_state['user_id'] = user_id 
            st.success(f"Welcome, {user_name}!")

            
            if user_role == 'Admin':
                st.session_state['dashboard'] = 'admin'
            else:
                st.session_state['dashboard'] = 'user'
            st.rerun() 
        else:
            st.error("Invalid email, password, or role. Please try again.")

    
    if st.button("Back to Homepage"):
        st.session_state['page'] = 'home'
        st.rerun()



def register_page():
    st.markdown("<div class='register-container'>", unsafe_allow_html=True)
    st.title("Register")

    registration_type = st.selectbox("Select Registration Type", ["Student/Faculty", "Admin"])

    if registration_type == "Student/Faculty":
        user_role = "User"
        user_type = st.selectbox("Select Your Role", ["Student", "Faculty"])

    elif registration_type == "Admin":
        user_role = "Admin"
        user_type = "Admin"  

    name = st.text_input("Name")
    email = st.text_input("Email")
    phone_number = st.text_input("Phone Number")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    if st.button("Register"):
        if password != confirm_password:
            st.error("Passwords do not match!")
        else:
            if name and email and phone_number and password:
                if registration_type == "Student/Faculty":
                    if register_user(name, email, phone_number, password, user_type, user_role):
                        st.success(f"Registration successful! Your role is: {user_role}. Please log in with your credentials.")
                        time.sleep(2)
                        st.session_state['page'] = 'login'
                        st.rerun()
                elif registration_type == "Admin":
                    if register_admin(name, email, phone_number, password):
                        st.success("Admin Registration successful! Please log in with your credentials.")
                        time.sleep(2)
                        st.session_state['page'] = 'login'
                        st.rerun()
            else:
                st.error("Please fill in all fields")

    
    if st.button("Back to Homepage"):
        st.session_state['page'] = 'home'
        st.rerun()


if 'page' not in st.session_state:
    st.session_state['page'] = 'home'

if 'logged_in' in st.session_state and st.session_state['logged_in']:
    if st.session_state['dashboard'] == 'admin':
        admin_dashboard()
    elif st.session_state['dashboard'] == 'user':
        user_dashboard()
else:
    if st.session_state['page'] == 'home':
        home_page()
    elif st.session_state['page'] == 'login':
        login_page()
    elif st.session_state['page'] == 'register':
        register_page()

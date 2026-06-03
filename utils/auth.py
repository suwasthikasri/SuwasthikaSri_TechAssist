"""
auth.py — Simple in-memory authentication for demo purposes.
Stores users in Streamlit session state (persists during the session).
"""
import streamlit as st
import hashlib
import re


def _hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def _init_user_store():
    if "user_store" not in st.session_state:
        
        st.session_state.user_store = {
            "demo@techcorp.com": {
                "name": "Demo User",
                "password": _hash("Demo@1234"),
                "department": "IT",
            }
        }


def register_user(name: str, email: str, department: str, password: str) -> tuple[bool, str]:
    _init_user_store()
    email = email.strip().lower()
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return False, "Invalid email format."
    if email in st.session_state.user_store:
        return False, "An account with this email already exists."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"\d", password):
        return False, "Password must contain at least one number."
    st.session_state.user_store[email] = {
        "name": name.strip(),
        "password": _hash(password),
        "department": department,
    }
    return True, "Account created successfully!"


def login_user(email: str, password: str) -> tuple[bool, str]:
    _init_user_store()
    email = email.strip().lower()
    users = st.session_state.user_store
    if email not in users:
        return False, "No account found with this email."
    if users[email]["password"] != _hash(password):
        return False, "Incorrect password."
    st.session_state.logged_in = True
    st.session_state.current_user = {
        "email": email,
        "name": users[email]["name"],
        "department": users[email]["department"],
    }
    return True, "Login successful!"


def logout_user():
    for key in ["logged_in", "current_user", "messages", "gemini_history",
                "tickets", "quick_reply_used", "rag_ready"]:
        st.session_state.pop(key, None)


def is_logged_in() -> bool:
    return st.session_state.get("logged_in", False)


def current_user() -> dict:
    return st.session_state.get("current_user", {})

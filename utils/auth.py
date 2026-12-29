import sqlite3
import bcrypt
import re
import streamlit as st
from utils.db import get_db_connection

def hash_password(password):
    """Hash a password for storing."""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

def check_password(password, hashed):
    """Verify a stored password against one provided by user."""
    try:
        # SQLite returns the hash as a string; bcrypt needs bytes
        if isinstance(hashed, str):
            hashed = hashed.encode('utf-8')
        return bcrypt.checkpw(password.encode('utf-8'), hashed)
    except (ValueError, TypeError):
        # Malformed/legacy hash in the database -> treat as failed login
        return False

def is_valid_email(email):
    """Check if the email format is valid."""
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None

def register_user(username, email, password):
    """Register a new user in the database."""
    if not username or not email or not password:
        return False, "All fields are required."
    if not is_valid_email(email):
        return False, "Invalid email format."
    if len(password) < 6:
        return False, "Password must be at least 6 characters long."
    
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        hashed_pw = hash_password(password).decode('utf-8')
        cursor.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, hashed_pw)
        )
        conn.commit()
        return True, "Registration successful! Please log in."
    except sqlite3.IntegrityError:
        return False, "Username or email already exists."
    finally:
        conn.close()

def login_user(username, password):
    """Authenticate a user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    
    if user and check_password(password, user['password_hash']):
        return True, "Login successful!"
    return False, "Invalid username or password."

def check_auth():
    """Guard function to protect internal pages."""
    if not st.session_state.get('authenticated'):
        st.warning("⚠️ Please log in to access this page. Return to the main page to log in.")
        st.stop()
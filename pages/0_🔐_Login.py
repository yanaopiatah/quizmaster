import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from auth import register_user, login_user, user_exists

st.set_page_config(page_title="Login - QuizMaster", page_icon="🔐", layout="centered")

# Custom CSS for better styling
st.markdown("""
<style>
    .login-container {
        max-width: 400px;
        margin: 0 auto;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f0f0f0;
        border-radius: 4px 4px 0px 0px;
        padding: 10px;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        background-color: #0066cc;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Check if already logged in
if "logged_in" in st.session_state and st.session_state.logged_in:
    st.switch_page("Home.py")

st.title("🔐 QuizMaster")
st.markdown("---")

# Tabs for login and register
tab1, tab2 = st.tabs(["🔓 Login", "📝 Register"])

# ============================================================================
# LOGIN TAB
# ============================================================================

with tab1:
    st.subheader("Welcome Back!")
    
    with st.form("login_form", clear_on_submit=False):
        username = st.text_input(
            "Username",
            placeholder="Enter your username",
            key="login_username"
        )
        
        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            key="login_password"
        )
        
        submit_button = st.form_submit_button("🔓 Login", use_container_width=True, type="primary")
        
        if submit_button:
            if not username or not password:
                st.error("Please enter both username and password!")
            else:
                success, message = login_user(username, password)
                
                if success:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success(message)
                    st.balloons()
                    st.switch_page("Home.py")
                else:
                    st.error(message)
    
    st.info("💡 Don't have an account? Register in the tab above!")

# ============================================================================
# REGISTER TAB
# ============================================================================

with tab2:
    st.subheader("Create New Account")
    
    with st.form("register_form", clear_on_submit=True):
        reg_username = st.text_input(
            "Username",
            placeholder="Choose a username (min 3 characters)",
            key="reg_username"
        )
        
        reg_email = st.text_input(
            "Email (optional)",
            placeholder="your@email.com",
            key="reg_email"
        )
        
        reg_password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter password (min 6 characters)",
            key="reg_password"
        )
        
        reg_password_confirm = st.text_input(
            "Confirm Password",
            type="password",
            placeholder="Confirm your password",
            key="reg_password_confirm"
        )
        
        submit_reg = st.form_submit_button("📝 Register", use_container_width=True, type="primary")
        
        if submit_reg:
            # Validation
            if not reg_username or not reg_password:
                st.error("Username and password are required!")
            elif len(reg_username) < 3:
                st.error("Username must be at least 3 characters!")
            elif len(reg_password) < 6:
                st.error("Password must be at least 6 characters!")
            elif reg_password != reg_password_confirm:
                st.error("Passwords do not match!")
            else:
                success, message = register_user(reg_username, reg_password, reg_email)
                
                if success:
                    st.success(message)
                    st.info("✅ Account created! Now login with your credentials.")
                else:
                    st.error(message)
    
    st.info("💡 Already have an account? Login in the tab above!")

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.85em;">
    <p>QuizMaster © 2026 | Master Your Knowledge</p>
    <p>🔒 Your data is stored securely on your device</p>
</div>
""", unsafe_allow_html=True)

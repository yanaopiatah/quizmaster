import streamlit as st
import json
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from auth import is_admin

# Page configuration - MUST be the first Streamlit command
st.set_page_config(
    page_title="QuizMaster",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Check if logged in - if not, redirect to login
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.info("👋 Welcome to QuizMaster! Please login to continue.")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔐 Login", use_container_width=True, type="primary"):
            st.switch_page("pages/0_🔐_Login.py")
    with col2:
        if st.button("📝 Register", use_container_width=True):
            st.switch_page("pages/0_🔐_Login.py")
    st.stop()

# Define the path to our data folder
DATA_DIR = Path(__file__).parent / "data"
QUESTIONS_FILE = DATA_DIR / "questions.json"

def load_questions():
    """Load questions from JSON file."""
    if QUESTIONS_FILE.exists():
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"categories": {}}

def get_categories():
    """Get list of available categories."""
    data = load_questions()
    return list(data.get("categories", {}).keys())

# Initialize session state
if "player_name" not in st.session_state:
    st.session_state.player_name = st.session_state.get("username", "")
if "selected_category" not in st.session_state:
    st.session_state.selected_category = None

# ============================================================================
# HEADER WITH USER INFO
# ============================================================================

col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    st.title("🎯 QuizMaster")

with col2:
    st.markdown("")
    username = st.session_state.get("username", "Player")
    user_info = f"👤 **{username}**"
    if is_admin(username):
        user_info += " 🔑"
    st.markdown(user_info)

with col3:
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.success("Logged out!")
        st.switch_page("pages/0_🔐_Login.py")

st.markdown("Test Your Knowledge!")
st.markdown("---")

# ============================================================================
# MAIN CONTENT
# ============================================================================

st.subheader("Choose a Category to Start Playing")

# Get categories
categories = get_categories()

if categories:
    col1, col2, col3 = st.columns(3)
    
    for idx, category in enumerate(categories):
        col = [col1, col2, col3][idx % 3]
        
        with col:
            if st.button(f"📚 {category}", use_container_width=True, key=f"cat_{idx}"):
                st.session_state.selected_category = category
                st.switch_page("pages/1_🎮_Quiz.py")
else:
    st.info("No categories available yet. Create one in the 'Create Your Quiz' section!")

st.markdown("---")

# Statistics
st.subheader("Quick Stats")

col1, col2, col3 = st.columns(3)

data = load_questions()
categories = get_categories()

with col1:
    st.metric("Total Categories", len(categories))

with col2:
    total_questions = sum(len(q) for q in data.get("categories", {}).values())
    st.metric("Total Questions", total_questions)

with col3:
    st.metric("Ready to Quiz?", "✅" if categories else "❌")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "QuizMaster © 2026 | Master Your Knowledge"
)

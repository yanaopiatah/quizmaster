import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from auth import (
    is_admin, get_all_users, get_user, disable_user, enable_user,
    make_admin, remove_admin, delete_user, load_users
)
import json
from pathlib import Path

st.set_page_config(page_title="Admin Dashboard - QuizMaster", page_icon="🔑")

# Check if logged in and is admin
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first!")
    st.switch_page("pages/0_🔐_Login.py")

username = st.session_state.username

if not is_admin(username):
    st.error("❌ You don't have admin access!")
    st.stop()

# ============================================================================
# PAGE HEADER
# ============================================================================

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.title("🔑 Admin Dashboard")

with col3:
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.success("Logged out!")
        st.switch_page("pages/0_🔐_Login.py")

st.markdown(f"Logged in as: **{username}** (Admin)")
st.markdown("---")

# ============================================================================
# STATISTICS
# ============================================================================

st.subheader("📊 System Statistics")

users = get_all_users()
total_users = len(users)
admin_users = sum(1 for u in users if u.get("is_admin", False))
active_users = sum(1 for u in users if u.get("is_active", True))

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Users", total_users)

with col2:
    st.metric("Active Users", active_users)

with col3:
    st.metric("Admin Users", admin_users)

with col4:
    st.metric("Disabled Users", total_users - active_users)

st.markdown("---")

# ============================================================================
# TABS
# ============================================================================

tab1, tab2, tab3 = st.tabs(["👥 User Management", "📊 Analytics", "⚙️ System"])

# ============================================================================
# TAB 1: USER MANAGEMENT
# ============================================================================

with tab1:
    st.subheader("User Management")
    
    # Search and filter
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        search_term = st.text_input("🔍 Search users", placeholder="Search by username or email")
    
    with col2:
        filter_status = st.selectbox(
            "Filter by status",
            ["All", "Active", "Disabled"]
        )
    
    with col3:
        filter_role = st.selectbox(
            "Filter by role",
            ["All", "Admin", "User"]
        )
    
    # Filter users
    filtered_users = []
    for u in users:
        # Search filter
        if search_term:
            if search_term.lower() not in u.get("username", "").lower() and \
               search_term.lower() not in u.get("email", "").lower():
                continue
        
        # Status filter
        if filter_status == "Active" and not u.get("is_active", True):
            continue
        if filter_status == "Disabled" and u.get("is_active", True):
            continue
        
        # Role filter
        if filter_role == "Admin" and not u.get("is_admin", False):
            continue
        if filter_role == "User" and u.get("is_admin", False):
            continue
        
        filtered_users.append(u)
    
    st.write(f"Showing {len(filtered_users)} of {total_users} users")
    
    # User list
    if filtered_users:
        for u in filtered_users:
            with st.expander(f"👤 **{u['username']}** | {u.get('email', 'No email')}"):
                col1, col2, col3, col4 = st.columns(4)
                
                # User Info
                with col1:
                    st.write("**Account Info:**")
                    st.write(f"Email: {u.get('email', 'Not set')}")
                    st.write(f"Created: {u.get('created_at', 'Unknown')[:10]}")
                    st.write(f"Last Login: {u.get('last_login', 'Never')[:10] if u.get('last_login') else 'Never'}")
                
                # Stats
                with col2:
                    st.write("**Statistics:**")
                    st.write(f"Games: {u.get('games_played', 0)}")
                    st.write(f"Total Score: {u.get('total_score', 0)}")
                    avg = u.get('total_score', 0) / max(u.get('games_played', 1), 1)
                    st.write(f"Avg Score: {avg:.1f}")
                
                # Status
                with col3:
                    st.write("**Status:**")
                    status = "🟢 Active" if u.get("is_active", True) else "🔴 Disabled"
                    st.write(status)
                    role = "🔑 Admin" if u.get("is_admin", False) else "👤 User"
                    st.write(role)
                
                # Actions
                with col4:
                    st.write("**Actions:**")
                    
                    # Disable/Enable
                    if u.get("is_active", True):
                        if st.button("🔴 Disable", key=f"disable_{u['username']}", use_container_width=True):
                            disable_user(u['username'])
                            st.success(f"Disabled {u['username']}")
                            st.rerun()
                    else:
                        if st.button("🟢 Enable", key=f"enable_{u['username']}", use_container_width=True):
                            enable_user(u['username'])
                            st.success(f"Enabled {u['username']}")
                            st.rerun()
                    
                    # Admin toggle
                    if u['username'] != username:  # Can't remove own admin
                        if u.get("is_admin", False):
                            if st.button("👤 Remove Admin", key=f"remove_admin_{u['username']}", use_container_width=True):
                                remove_admin(u['username'])
                                st.success(f"Removed admin from {u['username']}")
                                st.rerun()
                        else:
                            if st.button("🔑 Make Admin", key=f"make_admin_{u['username']}", use_container_width=True):
                                make_admin(u['username'])
                                st.success(f"Made {u['username']} admin")
                                st.rerun()
                    
                    # Delete
                    if u['username'] != username:  # Can't delete self
                        if st.button("🗑️ Delete", key=f"delete_{u['username']}", use_container_width=True, type="secondary"):
                            delete_user(u['username'])
                            st.success(f"Deleted {u['username']}")
                            st.rerun()
    else:
        st.info("No users found matching your filters.")

# ============================================================================
# TAB 2: ANALYTICS
# ============================================================================

with tab2:
    st.subheader("📊 Analytics")
    
    col1, col2 = st.columns(2)
    
    # User Growth
    with col1:
        st.write("**User Growth:**")
        user_dates = [u.get("created_at", "")[:10] for u in users]
        user_dates = [d for d in user_dates if d]
        
        if user_dates:
            from collections import Counter
            date_counts = Counter(user_dates)
            sorted_dates = sorted(date_counts.items())
            
            import pandas as pd
            df = pd.DataFrame(sorted_dates, columns=["Date", "New Users"])
            st.bar_chart(df.set_index("Date"))
        else:
            st.info("No data available")
    
    # Top Players
    with col2:
        st.write("**Top Players:**")
        users_with_games = [u for u in users if u.get("games_played", 0) > 0]
        users_with_games.sort(key=lambda x: x.get("total_score", 0), reverse=True)
        
        if users_with_games:
            import pandas as pd
            top_data = []
            for i, u in enumerate(users_with_games[:10], 1):
                avg = u.get('total_score', 0) / max(u.get('games_played', 1), 1)
                top_data.append({
                    "Rank": i,
                    "Username": u['username'],
                    "Score": u.get('total_score', 0),
                    "Games": u.get('games_played', 0),
                    "Avg": f"{avg:.1f}"
                })
            
            df = pd.DataFrame(top_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No games played yet")
    
    st.markdown("---")
    
    # Quiz Statistics
    st.write("**Quiz Statistics:**")
    
    DATA_DIR = Path(__file__).parent.parent / "data"
    QUESTIONS_FILE = DATA_DIR / "questions.json"
    
    if QUESTIONS_FILE.exists():
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
            quiz_data = json.load(f)
        
        categories = quiz_data.get("categories", {})
        
        if categories:
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Categories", len(categories))
            
            with col2:
                total_questions = sum(len(q) for q in categories.values())
                st.metric("Total Questions", total_questions)
            
            with col3:
                avg_questions = total_questions / len(categories) if categories else 0
                st.metric("Avg Questions/Category", f"{avg_questions:.1f}")
            
            st.write("**Questions by Category:**")
            cat_data = []
            for cat, questions in categories.items():
                cat_data.append({
                    "Category": cat,
                    "Questions": len(questions),
                    "Easy": sum(1 for q in questions if q.get("difficulty") == "easy"),
                    "Medium": sum(1 for q in questions if q.get("difficulty") == "medium"),
                    "Hard": sum(1 for q in questions if q.get("difficulty") == "hard")
                })
            
            import pandas as pd
            df = pd.DataFrame(cat_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No quizzes created yet")
    else:
        st.info("No quiz data found")

# ============================================================================
# TAB 3: SYSTEM
# ============================================================================

with tab3:
    st.subheader("⚙️ System Settings")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.write("**System Actions:**")
        
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
        
        if st.button("📊 Export Users (JSON)", use_container_width=True):
            import json
            users_json = json.dumps(users, indent=2)
            st.download_button(
                label="⬇️ Download Users JSON",
                data=users_json,
                file_name="users.json",
                mime="application/json"
            )
        
        if st.button("📊 Export Quiz Data (JSON)", use_container_width=True):
            DATA_DIR = Path(__file__).parent.parent / "data"
            QUESTIONS_FILE = DATA_DIR / "questions.json"
            
            if QUESTIONS_FILE.exists():
                with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
                    quiz_data = f.read()
                
                st.download_button(
                    label="⬇️ Download Quiz Data",
                    data=quiz_data,
                    file_name="questions.json",
                    mime="application/json"
                )
    
    with col2:
        st.write("**System Information:**")
        st.info("""
        **Admin Privileges:**
        - 👥 Manage all user accounts
        - 🔐 Enable/disable accounts
        - 🔑 Assign/remove admin status
        - 🗑️ Delete user accounts
        - 📊 View system analytics
        - 📥 Export data
        
        **Responsibilities:**
        - Maintain system security
        - Monitor user activity
        - Manage user disputes
        - Keep system clean and organized
        """)

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.85em;">
    <p>🔑 Admin Dashboard | QuizMaster © 2026</p>
    <p>Use your admin powers responsibly!</p>
</div>
""", unsafe_allow_html=True)

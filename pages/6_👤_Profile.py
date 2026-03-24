import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from auth import (
    get_user, update_user_profile, change_password, 
    load_users, update_user_stats
)

st.set_page_config(page_title="My Profile - QuizMaster", page_icon="👤")

# Check if logged in
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first!")
    st.switch_page("pages/0_🔐_Login.py")

username = st.session_state.username
user = get_user(username)

if not user:
    st.error("User not found!")
    st.stop()

# ============================================================================
# PAGE HEADER
# ============================================================================

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.markdown("")

with col2:
    st.title(f"{user.get('avatar_emoji', '👤')} {username}")

with col3:
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.success("Logged out!")
        st.switch_page("pages/0_🔐_Login.py")

st.markdown(f"**Email:** {user.get('email', 'Not set')}")
if user.get("is_admin"):
    st.markdown("🔑 **Admin Account**")

st.markdown("---")

# ============================================================================
# TABS
# ============================================================================

tab1, tab2, tab3, tab4 = st.tabs(["📊 Statistics", "⚙️ Settings", "🔐 Security", "❌ Account"])

# ============================================================================
# TAB 1: STATISTICS
# ============================================================================

with tab1:
    st.subheader("Your Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Games Played",
            user.get("games_played", 0)
        )
    
    with col2:
        st.metric(
            "Total Score",
            user.get("total_score", 0)
        )
    
    with col3:
        avg_score = user.get("total_score", 0) / max(user.get("games_played", 1), 1)
        st.metric(
            "Average Score",
            f"{avg_score:.1f}"
        )
    
    with col4:
        member_since = user.get("created_at", "Unknown")[:10]
        st.metric(
            "Member Since",
            member_since
        )
    
    st.markdown("---")
    
    # Category Statistics
    st.subheader("Performance by Category")
    
    category_stats = user.get("category_stats", {})
    
    if category_stats:
        stats_data = []
        for category, stats in category_stats.items():
            stats_data.append({
                "Category": category,
                "Games": stats.get("games", 0),
                "Total Score": stats.get("total_score", 0),
                "Avg Score": f"{stats.get('avg_score', 0):.1f}"
            })
        
        if stats_data:
            import pandas as pd
            df = pd.DataFrame(stats_data)
            st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No games played yet. Start playing to see your statistics!")

# ============================================================================
# TAB 2: SETTINGS
# ============================================================================

with tab2:
    st.subheader("Profile Settings")
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.markdown("**Avatar Emoji:**")
        current_emoji = user.get("avatar_emoji", "👤")
        new_emoji = st.text_input(
            "Choose an emoji",
            value=current_emoji,
            max_chars=1,
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("")
        st.markdown("")
        emoji_suggestions = st.checkbox("Need emoji suggestions? 👀")
        if emoji_suggestions:
            st.write("""
            Try: 👤 👨 👩 🧑 🙂 😊 😎 🤓 👨‍💼 👩‍💼
            """)
    
    st.markdown("**Bio:**")
    current_bio = user.get("bio", "")
    new_bio = st.text_area(
        "Tell us about yourself",
        value=current_bio,
        placeholder="Write a short bio (max 500 characters)",
        max_chars=500,
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    if st.button("💾 Save Changes", use_container_width=True, type="primary"):
        if update_user_profile(username, new_bio, new_emoji):
            st.success("✅ Profile updated!")
            st.rerun()
        else:
            st.error("Failed to update profile!")

# ============================================================================
# TAB 3: SECURITY
# ============================================================================

with tab3:
    st.subheader("Change Password")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("**Security Tip:** 🔒")
        st.info("""
        - Use a strong password
        - Mix uppercase and lowercase
        - Include numbers and symbols
        - At least 6 characters
        """)
    
    with col2:
        with st.form("password_form"):
            old_pwd = st.text_input(
                "Current Password",
                type="password",
                placeholder="Enter your current password"
            )
            
            new_pwd = st.text_input(
                "New Password",
                type="password",
                placeholder="Enter new password"
            )
            
            confirm_pwd = st.text_input(
                "Confirm New Password",
                type="password",
                placeholder="Confirm new password"
            )
            
            submit_pwd = st.form_submit_button("🔐 Change Password", use_container_width=True, type="primary")
            
            if submit_pwd:
                if not old_pwd or not new_pwd or not confirm_pwd:
                    st.error("All fields are required!")
                elif new_pwd != confirm_pwd:
                    st.error("New passwords don't match!")
                elif len(new_pwd) < 6:
                    st.error("New password must be at least 6 characters!")
                else:
                    from auth import change_password
                    success, message = change_password(username, old_pwd, new_pwd)
                    if success:
                        st.success(message)
                    else:
                        st.error(message)

# ============================================================================
# TAB 4: ACCOUNT
# ============================================================================

with tab4:
    st.subheader("Account Management")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Account Status:**")
        is_active = user.get("is_active", True)
        status = "🟢 Active" if is_active else "🔴 Disabled"
        st.write(status)
    
    with col2:
        st.markdown("**Account Type:**")
        acc_type = "🔑 Admin" if user.get("is_admin", False) else "👤 Regular User"
        st.write(acc_type)
    
    st.markdown("---")
    
    st.markdown("**Account Information:**")
    info_col1, info_col2 = st.columns(2)
    
    with info_col1:
        st.write(f"**Username:** {username}")
        st.write(f"**Email:** {user.get('email', 'Not set')}")
    
    with info_col2:
        created = user.get("created_at", "Unknown")[:10]
        last_login = user.get("last_login", "Never")
        if last_login != "Never":
            last_login = last_login[:10]
        st.write(f"**Created:** {created}")
        st.write(f"**Last Login:** {last_login}")
    
    st.markdown("---")
    
    st.warning("⚠️ **Danger Zone**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("❌ Delete Account", use_container_width=True, type="secondary"):
            st.session_state.show_delete_confirm = True
    
    with col2:
        if st.button("🚪 Logout", use_container_width=True, type="secondary"):
            st.session_state.logged_in = False
            st.session_state.username = None
            st.success("Logged out!")
            st.switch_page("pages/0_🔐_Login.py")
    
    # Delete confirmation
    if st.session_state.get("show_delete_confirm", False):
        st.error("Are you sure? This action cannot be undone!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🗑️ Yes, Delete My Account", use_container_width=True, type="primary"):
                from auth import delete_user
                delete_user(username)
                st.session_state.logged_in = False
                st.session_state.username = None
                st.success("Account deleted!")
                st.switch_page("pages/0_🔐_Login.py")
        
        with col2:
            if st.button("✅ Cancel", use_container_width=True):
                st.session_state.show_delete_confirm = False
                st.rerun()

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.85em;">
    <p>Made with ❤️ for QuizMaster</p>
</div>
""", unsafe_allow_html=True)

#!/usr/bin/env python3
"""
Quick setup script to create the first admin account
Run this once to bootstrap your system
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from auth import register_user, make_admin, get_user

def setup_first_admin():
    """Create the first admin account"""
    print("\n" + "="*50)
    print("🔑 QuizMaster - First Admin Setup")
    print("="*50 + "\n")
    
    # Get credentials
    username = input("Enter admin username (min 3 chars): ").strip()
    email = input("Enter admin email (optional): ").strip() or ""
    password = input("Enter admin password (min 6 chars): ").strip()
    password_confirm = input("Confirm password: ").strip()
    
    # Validation
    if len(username) < 3:
        print("❌ Username must be at least 3 characters!")
        return False
    
    if len(password) < 6:
        print("❌ Password must be at least 6 characters!")
        return False
    
    if password != password_confirm:
        print("❌ Passwords don't match!")
        return False
    
    # Register
    print("\n📝 Creating account...")
    success, message = register_user(username, password, email)
    
    if not success:
        print(f"❌ Registration failed: {message}")
        return False
    
    print(f"✅ {message}")
    
    # Make admin
    print("\n🔑 Making account admin...")
    if make_admin(username):
        print("✅ Account is now an admin!")
    else:
        print("❌ Failed to make account admin")
        return False
    
    # Confirm
    user = get_user(username)
    if user and user.get("is_admin"):
        print("\n" + "="*50)
        print("✅ SETUP COMPLETE!")
        print("="*50)
        print(f"\n Admin Account: {username}")
        print(f"  Email: {email if email else 'Not set'}")
        print(f"  Is Admin: {'Yes' if user.get('is_admin') else 'No'}")
        print("\nYou can now:")
        print("  1. Start the app: streamlit run Home.py")
        print("  2. Login with your credentials")
        print("  3. Access the Admin Dashboard")
        print("  4. Manage users and system")
        print("\n" + "="*50 + "\n")
        return True
    else:
        print("❌ Something went wrong!")
        return False

if __name__ == "__main__":
    try:
        success = setup_first_admin()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled!")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)

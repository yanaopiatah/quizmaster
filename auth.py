"""
Authentication system for QuizMaster
Handles user registration, login, profiles, and admin functionality
"""

import json
import hashlib
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent / "data"
USERS_FILE = DATA_DIR / "users.json"

def hash_password(password: str) -> str:
    """Hash a password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def load_users() -> dict:
    """Load users from JSON file."""
    if USERS_FILE.exists():
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"users": []}

def save_users(data: dict):
    """Save users to JSON file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def user_exists(username: str) -> bool:
    """Check if a user exists."""
    data = load_users()
    return any(u["username"] == username for u in data["users"])

def email_exists(email: str) -> bool:
    """Check if an email exists."""
    data = load_users()
    return any(u.get("email") == email for u in data["users"])

def register_user(username: str, password: str, email: str = "", is_admin: bool = False) -> tuple[bool, str]:
    """
    Register a new user.
    Returns (success, message)
    """
    if not username or len(username) < 3:
        return False, "Username must be at least 3 characters"
    
    if not password or len(password) < 6:
        return False, "Password must be at least 6 characters"
    
    if user_exists(username):
        return False, "Username already exists"
    
    if email and email_exists(email):
        return False, "Email already registered"
    
    data = load_users()
    
    new_user = {
        "username": username,
        "password_hash": hash_password(password),
        "email": email,
        "is_admin": is_admin,
        "bio": "",
        "avatar_emoji": "👤",
        "created_at": datetime.now().isoformat(),
        "last_login": None,
        "total_score": 0,
        "games_played": 0,
        "category_stats": {},
        "is_active": True
    }
    
    data["users"].append(new_user)
    save_users(data)
    
    return True, "Registration successful!"

def login_user(username: str, password: str) -> tuple[bool, str]:
    """
    Authenticate a user.
    Returns (success, message)
    """
    data = load_users()
    password_hash = hash_password(password)
    
    for user in data["users"]:
        if user["username"] == username and user["password_hash"] == password_hash:
            if not user.get("is_active", True):
                return False, "Account is disabled"
            # Update last login
            user["last_login"] = datetime.now().isoformat()
            save_users(data)
            return True, "Login successful!"
    
    return False, "Invalid username or password"

def get_user(username: str) -> dict:
    """Get user data by username."""
    data = load_users()
    for user in data["users"]:
        if user["username"] == username:
            return user
    return None

def is_admin(username: str) -> bool:
    """Check if user is an admin."""
    user = get_user(username)
    return user and user.get("is_admin", False)

def update_user_profile(username: str, bio: str = "", avatar_emoji: str = "") -> bool:
    """Update user profile information."""
    data = load_users()
    
    for user in data["users"]:
        if user["username"] == username:
            if bio:
                user["bio"] = bio
            if avatar_emoji:
                user["avatar_emoji"] = avatar_emoji
            save_users(data)
            return True
    
    return False

def change_password(username: str, old_password: str, new_password: str) -> tuple[bool, str]:
    """Change user password."""
    data = load_users()
    old_hash = hash_password(old_password)
    
    for user in data["users"]:
        if user["username"] == username:
            if user["password_hash"] != old_hash:
                return False, "Incorrect current password"
            if len(new_password) < 6:
                return False, "New password must be at least 6 characters"
            user["password_hash"] = hash_password(new_password)
            save_users(data)
            return True, "Password changed successfully!"
    
    return False, "User not found"

def update_user_stats(username: str, score: int, category: str) -> bool:
    """Update user statistics after a game."""
    data = load_users()
    
    for user in data["users"]:
        if user["username"] == username:
            user["total_score"] = user.get("total_score", 0) + score
            user["games_played"] = user.get("games_played", 0) + 1
            
            if "category_stats" not in user:
                user["category_stats"] = {}
            
            if category not in user["category_stats"]:
                user["category_stats"][category] = {
                    "games": 0,
                    "total_score": 0,
                    "avg_score": 0
                }
            
            stats = user["category_stats"][category]
            stats["games"] += 1
            stats["total_score"] += score
            stats["avg_score"] = stats["total_score"] / stats["games"]
            
            save_users(data)
            return True
    
    return False

def get_leaderboard(limit: int = 10) -> list:
    """Get top players by total score."""
    data = load_users()
    
    users_with_scores = [
        {
            "username": u["username"],
            "total_score": u.get("total_score", 0),
            "games_played": u.get("games_played", 0),
            "avg_score": u.get("total_score", 0) / max(u.get("games_played", 1), 1)
        }
        for u in data["users"]
        if u.get("games_played", 0) > 0
    ]
    
    return sorted(users_with_scores, key=lambda x: x["total_score"], reverse=True)[:limit]

def get_all_users() -> list:
    """Get all users (for admin)."""
    data = load_users()
    return data.get("users", [])

def disable_user(username: str) -> bool:
    """Disable a user account (admin function)."""
    data = load_users()
    
    for user in data["users"]:
        if user["username"] == username:
            user["is_active"] = False
            save_users(data)
            return True
    
    return False

def enable_user(username: str) -> bool:
    """Enable a user account (admin function)."""
    data = load_users()
    
    for user in data["users"]:
        if user["username"] == username:
            user["is_active"] = True
            save_users(data)
            return True
    
    return False

def make_admin(username: str) -> bool:
    """Make a user an admin (admin function)."""
    data = load_users()
    
    for user in data["users"]:
        if user["username"] == username:
            user["is_admin"] = True
            save_users(data)
            return True
    
    return False

def remove_admin(username: str) -> bool:
    """Remove admin privileges from a user (admin function)."""
    data = load_users()
    
    for user in data["users"]:
        if user["username"] == username:
            user["is_admin"] = False
            save_users(data)
            return True
    
    return False

def delete_user(username: str) -> bool:
    """Delete a user account (admin function)."""
    data = load_users()
    data["users"] = [u for u in data["users"] if u["username"] != username]
    save_users(data)
    return True

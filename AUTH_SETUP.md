# 🔐 Authentication System & User Profiles - Setup Guide

Your complete user authentication and profile system is now ready!

---

## ✨ What's New

### **1. Login/Register System** (Page: 🔐_Login.py)
- 📝 User registration with validation
- 🔓 Secure login authentication
- 🔐 Password hashing with SHA-256
- ✅ Email validation (optional)

### **2. User Profiles** (Page: 👤_Profile.py)
- 📊 Personal statistics dashboard
- 🎮 Performance tracking by category
- ⚙️ Profile customization (avatar emoji, bio)
- 🔐 Change password functionality
- ❌ Account management options

### **3. Admin Dashboard** (Page: 🔑_Admin.py)
- 👥 Complete user management system
- 🔴 Disable/enable user accounts
- 🔑 Assign/remove admin privileges
- 🗑️ Delete user accounts
- 📊 System analytics & insights
- 📥 Export user and quiz data

### **4. Enhanced Home Page**
- 🔓 Automatic login requirement
- 👤 User greeting and logout button
- 🔑 Admin indicator for admins

---

## 🚀 Quick Start

### **First-Time Setup**

1. **Login redirect is now active:**
   - All visitors must login/register before accessing the app
   - First user can register freely
   - Subsequent users can register or login

2. **Start the app:**
   ```bash
   streamlit run Home.py
   ```

3. **Create your first account:**
   - Click "Register" on the login page
   - Choose username, password, and optional email
   - Click "Register" button

4. **Login with your account:**
   - Use username and password you just created
   - Click "Login" button

---

## 📋 User Features

### **Registration**
- ✅ Minimum 3 characters for username
- ✅ Minimum 6 characters for password
- ✅ Email validation (optional)
- ✅ Duplicate check for usernames
- ✅ Duplicate check for emails

### **Login**
- ✅ Username/password authentication
- ✅ Session persistence
- ✅ Last login tracking
- ✅ Account status check

### **Profile Page**
- 📊 View your statistics
- 📈 Performance by category
- 🎮 Games played & total score
- ⚙️ Edit profile (avatar, bio)
- 🔐 Change password
- ❌ Delete account option

---

## 🔑 Admin Features

### **How to Become Admin**

**Method 1: Edit users.json manually (on first run)**
```json
{
  "username": "admin",
  "password_hash": "...",
  "is_admin": true,
  ...
}
```

**Method 2: Another admin can make you admin**
- Go to Admin Dashboard
- Search for your username
- Click "Make Admin"

### **Admin Dashboard Pages**

#### **👥 User Management**
- Search users by username or email
- Filter by status (active/disabled)
- Filter by role (admin/user)
- Expand each user to see:
  - Account info
  - Statistics
  - Status
  - Action buttons

#### **📊 Analytics**
- View user growth over time
- See top 10 players
- Quiz statistics by category
- Questions per difficulty level

#### **⚙️ System**
- Refresh data button
- Export users as JSON
- Export quiz data as JSON
- System information

### **Admin Actions**
- 🟢 Enable/disable accounts
- 🔑 Make/remove admin status
- 🗑️ Delete user accounts
- 📊 View detailed statistics
- 📥 Export all data

---

## 🗂️ File Structure

```
├── Home.py                          # Main page (now with auth)
├── auth.py                          # Authentication module (ENHANCED)
├── pages/
│   ├── 0_🔐_Login.py               # Login & Register (NEW)
│   ├── 1_🎮_Quiz.py                # Quiz Game
│   ├── 2_🏆_Highscores.py          # Leaderboard
│   ├── 3_📚_Categories.py          # Quiz Categories
│   ├── 4_🤖_AI_Generator.py        # AI Quiz Generator
│   ├── 5_✏️_Create_Quiz.py         # Create Own Quiz
│   ├── 6_👤_Profile.py              # User Profile (NEW)
│   └── 7_🔑_Admin.py                # Admin Dashboard (NEW)
└── data/
    └── users.json                   # User data storage (ENCRYPTED passwords)
```

---

## 🔒 Security Features

- ✅ SHA-256 password hashing (not plain text)
- ✅ Session-based authentication
- ✅ Account status tracking
- ✅ Last login monitoring
- ✅ Admin privilege protection
- ✅ User activity tracking

---

## 📊 User Data Structure

```json
{
  "username": "john_doe",
  "password_hash": "abc123...",
  "email": "john@example.com",
  "is_admin": false,
  "is_active": true,
  "avatar_emoji": "😊",
  "bio": "I love quizzes!",
  "created_at": "2026-03-24T10:30:00",
  "last_login": "2026-03-24T15:45:00",
  "total_score": 450,
  "games_played": 12,
  "category_stats": {
    "Python": {
      "games": 5,
      "total_score": 150,
      "avg_score": 30.0
    }
  }
}
```

---

## 🎯 Navigation

### **User Pages (Available to All)**
- 🏠 Home - Category selection and quick stats
- 🎮 Quiz - Play quizzes
- 🏆 Highscores - View leaderboard
- 📚 Categories - Browse all quizzes
- 🤖 AI Generator - Generate questions with AI
- ✏️ Create Quiz - Create your own questions
- 👤 Profile - View and edit your profile

### **Admin Only Pages**
- 🔑 Admin Dashboard - Full system control

---

## ⚙️ Configuration

### **To Create First Admin (Recommended)**

1. Register normally as a user
2. Edit `data/users.json`
3. Find your user entry
4. Change `"is_admin": false` to `"is_admin": true`
5. Save file

Now you're an admin!

---

## 🐛 Troubleshooting

### **"Unexpected login redirect"**
- This is normal! Authentication is active
- All users must be logged in

### **"Can't create account"**
- Make sure username is 3+ characters
- Make sure password is 6+ characters
- Username might already exist

### **"Can't login"**
- Check username spelling (case-sensitive)
- Check password is correct
- Try resetting password from profile

### **"Admin access denied"**
- Check if your account is marked as admin
- Ask another admin to make you admin
- Or edit users.json directly

---

## 🎉 Features Summary

| Feature | User | Admin |
|---------|------|-------|
| Login/Register | ✅ | ✅ |
| Play Quizzes | ✅ | ✅ |
| View Profile | ✅ | ✅ |
| Edit Profile | ✅ | ✅ |
| Change Password | ✅ | ✅ |
| View Leaderboard | ✅ | ✅ |
| Create Quizzes | ✅ | ✅ |
| AI Generator | ✅ | ✅ |
| View Users | ❌ | ✅ |
| Manage Users | ❌ | ✅ |
| Export Data | ❌ | ✅ |
| View Analytics | ❌ | ✅ |

---

## 📝 Next Steps

1. ✅ Start the app: `streamlit run Home.py`
2. ✅ Register your first account
3. ✅ Play some quizzes
4. ✅ Check your profile
5. ✅ (Optional) Make yourself admin
6. ✅ Explore the admin dashboard
7. ✅ Invite others to play!

---

Enjoy! 🎉

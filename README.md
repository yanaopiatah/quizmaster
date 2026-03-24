# 🎯 QuizMaster - Interactive Quiz Application

A comprehensive, educational quiz application built with Streamlit for S6 Informatics students. This project demonstrates web development fundamentals including Git version control, session state management, JSON data persistence, and SQLite databases.

## 🌟 Features

### Phase 1: Core Application
- **Home Page**: Player registration and category selection
- **Quiz Engine**: Interactive quiz gameplay with immediate feedback
- **Scoring System**: Points-based scoring with difficulty levels
- **Leaderboard**: Top 10 scores display with statistics
- **Categories**: Browse available quiz categories with question previews
- **AI Quiz Generator**: Create custom quizzes using online Hugging Face models or local downloaded models

### Phase 2: Database Integration
- SQLite database for persistent data storage
- User authentication system
- Admin functionality for question management

## 📋 Project Structure

```
s6-quizmaster-yourname/
├── .streamlit/
│   └── config.toml              # Streamlit UI configuration
├── data/
│   ├── questions.json           # Quiz questions (Phase 1)
│   ├── highscores.json          # Player scores (Phase 1)
│   └── quizmaster.db            # SQLite database (Phase 2)
├── pages/
│   ├── 1_🎮_Quiz.py             # Main quiz game page
│   ├── 2_🏆_Highscores.py       # Leaderboard
│   └── 3_📚_Categories.py       # Category overview
├── Home.py                       # Entry point
├── database.py                   # Database functions (Phase 2)
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- Git
- Visual Studio Code (optional but recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/s6-quizmaster-yourname.git
   cd s6-quizmaster-yourname
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   > **Note:** For AI features, `transformers` and `torch` are included. Local models will download automatically when first used.

4. **Run the application**
   ```bash
   streamlit run Home.py
   ```

The app will open at `http://localhost:8501`

## 📚 Learning Path

### Part 0: Prerequisites and Setup
Ensure your development environment is properly configured with Python, Git, and VS Code.

### Part 1: Understanding the Foundations
- Learn about the client-server model and HTTP protocol
- Understand Streamlit's execution model (script reruns on every interaction)
- Master file system paths with `pathlib`

### Part 2: Git and Version Control
- Understand the three states of Git (Working Directory, Staging Area, Repository)
- Learn branching and merging workflows
- Practice good commit message habits

### Part 3: Project Setup and Structure
- Create directory structure with purpose for each folder
- Configure Streamlit with `config.toml`
- Set up `requirements.txt` for dependency management
- Use virtual environments for project isolation

### Part 4: Building the Home Page
- Create the entry point with `st.set_page_config()`
- Implement player name input and category selection
- Use columns layout for UI organization

### Part 5: JSON and Data Persistence
- Understand JSON structure and its relationship to Python dicts
- Load and save quiz questions from JSON files
- Work with nested data structures

### Part 6: Session State Mastery
- Master `st.session_state` for persistent data across reruns
- Initialize session state variables safely
- Implement reset functions for game state

### Part 7: Building the Quiz Engine
- Implement game logic (start, check answers, next question)
- Create UI components (question display, answer buttons)
- Handle game flow and results display
- Save scores to persistent storage

### Part 8: Highscores and Categories
- Create leaderboard with pandas DataFrames
- Display statistics and rankings
- Browse quiz categories with question previews

### Part 9: Phase 2 - SQLite Database
- Design relational database schema with multiple tables
- Implement user authentication with password hashing
- Replace JSON file storage with database queries
- Use SQL operations (CREATE, INSERT, SELECT, UPDATE)

## 🎮 How to Play

1. **Enter Your Name**: Type your name on the home page
2. **Select Category**: Choose from available quiz categories
3. **Answer Questions**: Click the correct answer button
4. **View Feedback**: See instant feedback and point calculations
5. **Check Results**: View your final score and accuracy
6. **View Leaderboard**: See top scores in the Hall of Fame

## 🎯 Key Concepts Explained

### The Streamlit Execution Model
Every user interaction causes Streamlit to rerun your entire script from top to bottom. This is fundamentally different from traditional event-driven programming.

```python
# Without Session State - DOESN'T WORK
counter = 0
if st.button("Increment"):
    counter += 1  # Resets to 0 on every rerun!
st.write(counter)

# With Session State - WORKS!
if "counter" not in st.session_state:
    st.session_state.counter = 0
if st.button("Increment"):
    st.session_state.counter += 1
st.write(st.session_state.counter)  # Persists correctly
```

### Session State Variables
The application uses these session state variables:

| Variable | Type | Purpose |
|----------|------|---------|
| `player_name` | str | Current player's name |
| `selected_category` | str | Currently selected quiz category |
| `game_active` | bool | Whether a quiz is in progress |
| `current_question_index` | int | Index of current question |
| `score` | int | Player's current score |
| `correct_answers` | int | Count of correct answers |
| `questions` | list | Shuffled questions for current game |
| `answered_current` | bool | Whether current question is answered |
| `selected_answer` | int | Index of selected answer |
| `show_result` | bool | Whether to show game results |

### JSON Data Structure
Questions are stored in a hierarchical JSON structure:

```json
{
    "categories": {
        "Mathematics": [
            {
                "id": 1,
                "question": "What is 7 × 8?",
                "options": ["54", "56", "58", "64"],
                "correct": 1,
                "difficulty": "easy",
                "points": 10
            }
        ]
    }
}
```

- `correct` is the 0-based index of the correct answer in `options`
- `difficulty` determines visual representation and can affect scoring
- `points` are awarded when the question is answered correctly

### SQL and Databases
Phase 2 introduces SQLite for better data management:

```sql
-- Create users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    is_admin BOOLEAN DEFAULT FALSE
);

-- Save a score
INSERT INTO scores (user_id, category, score, correct_answers, total_questions)
VALUES (?, ?, ?, ?, ?);

-- Get top scores
SELECT s.*, u.username FROM scores s
JOIN users u ON s.user_id = u.id
ORDER BY s.score DESC LIMIT 10;
```

## 🔐 Security Considerations

- Passwords are hashed using SHA-256 (Phase 2)
- For production, use `bcrypt` instead of SHA-256
- SQL queries use parameterized statements to prevent SQL injection
- Never store sensitive data in session state

## 📊 Available Question Categories

1. **Mathematics**: Algebra, geometry, and calculus questions
2. **Computer Science**: Programming and data structure questions
3. **General Knowledge**: Trivia from history, geography, and science

Each category has 5 sample questions with varying difficulty levels.

## 🤝 Git Workflow

### Initial Setup
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Feature Development
```bash
git checkout -b feature/quiz-timer
# Make changes
git add .
git commit -m "Add countdown timer to quiz page"
git push origin feature/quiz-timer
```

### Merge to Main
```bash
git checkout main
git merge feature/quiz-timer
git push origin main
```

## 📝 Extending the Application

### Add New Questions
Edit `data/questions.json` to add more questions. Follow the existing structure.

### Customize Styling
Edit `.streamlit/config.toml` to change colors, fonts, and layout.

### Phase 2: Database Migration
Run `database.py` to initialize SQLite tables, then modify app pages to use database functions instead of JSON files.

## 🐛 Troubleshooting

**"Module not found" error**
```bash
pip install -r requirements.txt
```

**"Port already in use"**
```bash
streamlit run Home.py --server.port 8502
```

**Session State not persisting**
Always check if key exists before assigning:
```python
if "key" not in st.session_state:
    st.session_state.key = initial_value
```

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [Git Documentation](https://git-scm.com/doc)
- [Python JSON Module](https://docs.python.org/3/library/json.html)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [pandas Documentation](https://pandas.pydata.org/docs/)

## 📄 License

This project is created for educational purposes in S6 Informatics.

## ✨ Credits

Built with ❤️ for S6 Informatics students to learn full-stack web development concepts.

---

**Happy Quizzing! 🎉**

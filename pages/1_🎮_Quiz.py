import streamlit as st
import json
import random
from pathlib import Path
from datetime import datetime

st.set_page_config(page_title="Quiz - QuizMaster", page_icon="🎮")

# Constants
DATA_DIR = Path(__file__).parent.parent / "data"
QUESTIONS_FILE = DATA_DIR / "questions.json"
HIGHSCORES_FILE = DATA_DIR / "highscores.json"

# ============== DATA FUNCTIONS ==============

def load_questions():
    """Load all questions from JSON."""
    if QUESTIONS_FILE.exists():
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"categories": {}}

def save_highscore(name, score, category, correct, total):
    """Save a highscore to the JSON file."""
    if HIGHSCORES_FILE.exists():
        with open(HIGHSCORES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = {"scores": []}
    
    new_entry = {
        "name": name,
        "score": score,
        "category": category,
        "correct_answers": correct,
        "total_questions": total,
        "date": datetime.now().isoformat()
    }
    
    data["scores"].append(new_entry)
    
    # Sort by score (descending) and keep top 10
    data["scores"] = sorted(
        data["scores"], 
        key=lambda x: x["score"], 
        reverse=True
    )[:10]
    
    with open(HIGHSCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# ============== SESSION STATE ==============

def init_session_state():
    defaults = {
        "player_name": "",
        "selected_category": None,
        "game_active": False,
        "current_question_index": 0,
        "score": 0,
        "correct_answers": 0,
        "questions": [],
        "answered_current": False,
        "selected_answer": None,
        "show_result": False
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_session_state()

# ============== GAME LOGIC ==============

def start_game():
    """Initialize a new quiz game."""
    data = load_questions()
    category = st.session_state.selected_category
    
    if category and category in data["categories"]:
        questions = data["categories"][category].copy()
        random.shuffle(questions)  # Randomize order
        
        st.session_state.questions = questions
        st.session_state.game_active = True
        st.session_state.current_question_index = 0
        st.session_state.score = 0
        st.session_state.correct_answers = 0
        st.session_state.answered_current = False
        st.session_state.selected_answer = None
        st.session_state.show_result = False

def check_answer(selected_index: int, correct_index: int, points: int):
    """Check if the selected answer is correct."""
    st.session_state.answered_current = True
    st.session_state.selected_answer = selected_index
    
    if selected_index == correct_index:
        st.session_state.score += points
        st.session_state.correct_answers += 1
        return True
    return False

def next_question():
    """Move to the next question or end the game."""
    if st.session_state.current_question_index < len(st.session_state.questions) - 1:
        st.session_state.current_question_index += 1
        st.session_state.answered_current = False
        st.session_state.selected_answer = None
    else:
        end_game()

def end_game():
    """End the quiz and save score."""
    st.session_state.game_active = False
    st.session_state.show_result = True
    
    # Save highscore
    save_highscore(
        name=st.session_state.player_name,
        score=st.session_state.score,
        category=st.session_state.selected_category,
        correct=st.session_state.correct_answers,
        total=len(st.session_state.questions)
    )

# ============== UI COMPONENTS ==============

def show_question():
    """Display the current question."""
    questions = st.session_state.questions
    idx = st.session_state.current_question_index
    q = questions[idx]
    
    # Progress bar
    progress = (idx + 1) / len(questions)
    st.progress(progress)
    st.write(f"Question {idx + 1} of {len(questions)}")
    
    # Score display
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Score", st.session_state.score)
    with col2:
        st.metric("Correct", f"{st.session_state.correct_answers}/{idx}")
    
    st.markdown("---")
    
    # Question
    st.subheader(q["question"])
    
    difficulty_colors = {"easy": "🟢", "medium": "🟡", "hard": "🔴"}
    st.caption(f"{difficulty_colors.get(q['difficulty'], '⚪')} {q['difficulty'].title()} • {q['points']} points")
    
    # Answer buttons
    if not st.session_state.answered_current:
        for i, option in enumerate(q["options"]):
            if st.button(option, key=f"opt_{i}", use_container_width=True):
                is_correct = check_answer(i, q["correct"], q["points"])
                st.rerun()
    else:
        # Show results
        for i, option in enumerate(q["options"]):
            if i == q["correct"]:
                st.success(f"✓ {option}")
            elif i == st.session_state.selected_answer:
                st.error(f"✗ {option}")
            else:
                st.write(f"  {option}")
        
        # Feedback
        if st.session_state.selected_answer == q["correct"]:
            st.balloons()
            st.success(f"🎉 Correct! +{q['points']} points")
        else:
            st.error("❌ Wrong answer!")
        
        # Next button
        if st.button("Next Question →", type="primary"):
            next_question()
            st.rerun()

def show_results():
    """Display the final results."""
    st.title("🏆 Quiz Complete!")
    
    total = len(st.session_state.questions)
    correct = st.session_state.correct_answers
    score = st.session_state.score
    
    # Calculate percentage
    percentage = (correct / total) * 100 if total > 0 else 0
    
    # Display metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Final Score", score)
    with col2:
        st.metric("Correct Answers", f"{correct}/{total}")
    with col3:
        st.metric("Accuracy", f"{percentage:.0f}%")
    
    # Grade
    if percentage >= 90:
        st.success("🌟 Excellent! You're a master!")
    elif percentage >= 70:
        st.success("👍 Great job! Well done!")
    elif percentage >= 50:
        st.warning("📚 Good effort! Keep practicing!")
    else:
        st.info("💪 Don't give up! Try again!")
    
    st.markdown("---")
    
    # Action buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Play Again", use_container_width=True):
            st.session_state.show_result = False
            start_game()
            st.rerun()
    with col2:
        if st.button("🏠 Back to Home", use_container_width=True):
            st.session_state.show_result = False
            st.switch_page("Home.py")

# ============== MAIN PAGE ==============

st.title("🎮 Quiz Time!")

# Check if player has started properly
if not st.session_state.player_name:
    st.warning("Please enter your name on the Home page first.")
    if st.button("Go to Home"):
        st.switch_page("Home.py")

elif st.session_state.show_result:
    show_results()

elif not st.session_state.game_active:
    st.write(f"Welcome, **{st.session_state.player_name}**!")
    
    if st.session_state.selected_category:
        st.write(f"Category: **{st.session_state.selected_category}**")
        
        if st.button("🚀 Start Quiz", type="primary"):
            start_game()
            st.rerun()
    else:
        st.warning("Please select a category on the Home page.")
        if st.button("Go to Home"):
            st.switch_page("Home.py")

else:
    show_question()

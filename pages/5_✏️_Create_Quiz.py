import streamlit as st
import json
from pathlib import Path
from datetime import datetime

st.set_page_config(page_title="Create Your Quiz - QuizMaster", page_icon="✏️")

# --- Data paths
DATA_DIR = Path(__file__).parent.parent / "data"
QUESTIONS_FILE = DATA_DIR / "questions.json"


def load_questions():
    """Load all questions from JSON file."""
    if QUESTIONS_FILE.exists():
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"categories": {}}


def save_questions(data):
    """Save questions to JSON file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(QUESTIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def get_next_question_id(data):
    """Get the next available question ID."""
    all_ids = []
    for cat_questions in data.get("categories", {}).values():
        all_ids.extend([q.get("id", 0) for q in cat_questions])
    return max(all_ids) if all_ids else 0


# Initialize session state
if "quiz_category" not in st.session_state:
    st.session_state.quiz_category = ""
if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []
if "editing_index" not in st.session_state:
    st.session_state.editing_index = None
if "show_form" not in st.session_state:
    st.session_state.show_form = False


# ============================================================================
# PAGE TITLE & INTRO
# ============================================================================

st.title("✏️ Create Your Own Quiz")
st.markdown("Build custom quiz questions from scratch!")

st.markdown("---")

# ============================================================================
# SECTION 1: Category Selection/Creation
# ============================================================================

st.subheader("Step 1️⃣: Choose or Create Category")

data = load_questions()
existing_categories = list(data.get("categories", {}).keys())

col1, col2 = st.columns([2, 1])

with col1:
    mode = st.radio(
        "Category Mode:",
        ["Create New Category", "Edit Existing Category"],
        horizontal=True
    )

with col2:
    st.markdown("")  # Spacing

if mode == "Create New Category":
    category_name = st.text_input(
        "New Category Name",
        placeholder="e.g., Python Basics, World Capitals, Biology 101",
        value=st.session_state.quiz_category
    )
    
    if category_name:
        if category_name in existing_categories:
            st.warning(f"⚠️ Category '{category_name}' already exists. Questions will be appended to it.")
        st.session_state.quiz_category = category_name
        st.session_state.quiz_questions = []
else:
    if existing_categories:
        selected_category = st.selectbox(
            "Select Category to Edit",
            existing_categories,
            index=0 if existing_categories else None
        )
        st.session_state.quiz_category = selected_category
        st.session_state.quiz_questions = data["categories"][selected_category].copy()
    else:
        st.info("No existing categories. Create a new one instead!")
        st.session_state.quiz_category = ""
        st.session_state.quiz_questions = []

# ============================================================================
# SECTION 2: Add/Edit Questions
# ============================================================================

if st.session_state.quiz_category:
    st.markdown("---")
    st.subheader("Step 2️⃣: Add Questions")
    
    # Question form
    st.markdown("### 📝 Question Builder")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        difficulty = st.selectbox(
            "Difficulty",
            ["easy", "medium", "hard"],
            key="q_difficulty"
        )
    
    with col2:
        points_map = {"easy": 10, "medium": 15, "hard": 20}
        points = points_map[difficulty]
        st.metric("Points", points)
    
    with col3:
        st.markdown("")  # Spacing
    
    # Question text
    question_text = st.text_area(
        "Question Text",
        placeholder="Type your question here... (end with ?)",
        height=80,
        key="q_text"
    )
    
    # Options
    st.markdown("**Options (4 required):**")
    col1, col2 = st.columns(2)
    
    with col1:
        option1 = st.text_input("Option A", placeholder="First option", key="q_opt1")
        option3 = st.text_input("Option C", placeholder="Third option", key="q_opt3")
    
    with col2:
        option2 = st.text_input("Option B", placeholder="Second option", key="q_opt2")
        option4 = st.text_input("Option D", placeholder="Fourth option", key="q_opt4")
    
    options = [option1, option2, option3, option4]
    
    # Correct answer
    correct_answer = st.selectbox(
        "Select Correct Answer",
        ["A", "B", "C", "D"],
        format_func=lambda x: f"{x}: {options[ord(x)-65] if ord(x)-65 < len(options) else '(not set)'}",
        key="q_correct"
    )
    
    correct_index = ord(correct_answer) - 65
    
    # Add question button
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("➕ Add Question", use_container_width=True, type="primary"):
            # Validation
            if not question_text.strip():
                st.error("Please enter a question!")
            elif not all(options):
                st.error("Please fill all 4 options!")
            else:
                new_question = {
                    "id": 0,  # Will be set on save
                    "question": question_text.strip(),
                    "options": options,
                    "correct": correct_index,
                    "difficulty": difficulty,
                    "points": points_map[difficulty]
                }
                st.session_state.quiz_questions.append(new_question)
                
                # Clear form
                st.session_state.q_text = ""
                st.session_state.q_opt1 = ""
                st.session_state.q_opt2 = ""
                st.session_state.q_opt3 = ""
                st.session_state.q_opt4 = ""
                
                st.success(f"✅ Added question {len(st.session_state.quiz_questions)}")
                st.rerun()
    
    with col2:
        if st.button("🔄 Clear Form", use_container_width=True):
            st.session_state.q_text = ""
            st.session_state.q_opt1 = ""
            st.session_state.q_opt2 = ""
            st.session_state.q_opt3 = ""
            st.session_state.q_opt4 = ""
            st.rerun()
    
    # ========================================================================
    # SECTION 3: Preview & Manage Questions
    # ========================================================================
    
    st.markdown("---")
    st.subheader("Step 3️⃣: Review Questions")
    
    if st.session_state.quiz_questions:
        st.info(f"📋 {len(st.session_state.quiz_questions)} questions added")
        
        # Display all questions
        for idx, q in enumerate(st.session_state.quiz_questions, 1):
            with st.expander(f"**Q{idx}:** {q['question'][:60]}...", expanded=(idx==1)):
                # Display question
                st.write(f"**Question:** {q['question']}")
                
                col1, col2, col3 = st.columns([1, 1, 1])
                
                with col1:
                    st.write(f"**Difficulty:** {q['difficulty']}")
                with col2:
                    st.write(f"**Points:** {q['points']}")
                with col3:
                    st.write(f"**ID:** {q.get('id', 'Not saved')}")
                
                # Display options
                st.write("**Options:**")
                for j, option in enumerate(q['options']):
                    correct_mark = " ✓ (CORRECT)" if j == q['correct'] else ""
                    st.write(f"  {chr(65+j)}. {option}{correct_mark}")
                
                # Edit/Delete buttons
                col1, col2, col3 = st.columns([1, 1, 2])
                
                with col1:
                    if st.button("✏️ Edit", key=f"edit_{idx}", use_container_width=True):
                        st.session_state.editing_index = idx - 1
                        st.rerun()
                
                with col2:
                    if st.button("🗑️ Delete", key=f"del_{idx}", use_container_width=True):
                        st.session_state.quiz_questions.pop(idx - 1)
                        st.success("Question deleted!")
                        st.rerun()
        
        # ====================================================================
        # SECTION 4: Save Quiz
        # ====================================================================
        
        st.markdown("---")
        st.subheader("Step 4️⃣: Save Your Quiz")
        
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            if st.button("💾 Save Quiz", use_container_width=True, type="primary"):
                # Load current data
                current_data = load_questions()
                next_id = get_next_question_id(current_data) + 1
                
                # Assign IDs
                for idx, q in enumerate(st.session_state.quiz_questions):
                    q["id"] = next_id + idx
                
                # Update or create category
                if st.session_state.quiz_category not in current_data["categories"]:
                    current_data["categories"][st.session_state.quiz_category] = []
                
                current_data["categories"][st.session_state.quiz_category] = st.session_state.quiz_questions
                
                # Save
                save_questions(current_data)
                
                st.success(f"✅ Saved {len(st.session_state.quiz_questions)} questions to '{st.session_state.quiz_category}'")
                st.balloons()
        
        with col2:
            if st.button("▶️ Play Now", use_container_width=True, type="secondary"):
                st.session_state["questions"] = st.session_state.quiz_questions.copy()
                st.session_state["game_active"] = True
                st.session_state["current_question_index"] = 0
                st.session_state["score"] = 0
                st.session_state["correct_answers"] = 0
                st.session_state["answered_current"] = False
                st.session_state["selected_answer"] = None
                st.session_state["show_result"] = False
                st.session_state.setdefault("player_name", "Player")
                st.session_state["selected_category"] = st.session_state.quiz_category
                st.switch_page("pages/1_🎮_Quiz.py")
        
        with col3:
            if st.button("🔄 Start Over", use_container_width=True):
                st.session_state.quiz_questions = []
                st.session_state.quiz_category = ""
                st.rerun()
    
    else:
        st.info("👆 Add questions above to get started!")

else:
    st.warning("👆 Please select or create a category first!")

# ============================================================================
# TIPS & HELP
# ============================================================================

st.markdown("---")
st.subheader("💡 Tips for Creating Great Quizzes")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **✅ Best Practices:**
    - Be specific and clear with questions
    - Make options plausible but distinct
    - Use 1-2 word options for factual questions
    - Vary difficulty levels in a quiz
    - Test your quiz before sharing
    """)

with col2:
    st.markdown("""
    **🎯 Question Tips:**
    - Start with easy questions to warm up
    - Mix question types (definitions, facts, concepts)
    - Avoid trick questions
    - Make each option roughly equal length
    - Check grammar and spelling
    """)

# ============================================================================
# STATS
# ============================================================================

st.markdown("---")
st.subheader("📊 Quiz Statistics")

data = load_questions()
categories = data.get("categories", {})

if categories:
    total_questions = sum(len(questions) for questions in categories.values())
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Categories", len(categories))
    with col2:
        st.metric("Total Questions", total_questions)
    with col3:
        st.metric("Avg per Category", round(total_questions / len(categories), 1))
    
    st.markdown("**Categories:**")
    for cat, cat_questions in categories.items():
        emoji = "📚"
        st.write(f"{emoji} **{cat}**: {len(cat_questions)} questions")
else:
    st.info("No quizzes created yet. Start creating one!")

import streamlit as st
import json
from pathlib import Path

st.set_page_config(page_title="Categories - QuizMaster", page_icon="📚")

DATA_DIR = Path(__file__).parent.parent / "data"
QUESTIONS_FILE = DATA_DIR / "questions.json"

def load_questions():
    if QUESTIONS_FILE.exists():
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"categories": {}}

st.title("📚 Quiz Categories")

data = load_questions()
categories = data.get("categories", {})

if categories:
    for name, questions in categories.items():
        with st.expander(f"**{name}** ({len(questions)} questions)", expanded=False):
            # Count by difficulty
            difficulties = {}
            total_points = 0
            
            for q in questions:
                diff = q.get("difficulty", "unknown")
                difficulties[diff] = difficulties.get(diff, 0) + 1
                total_points += q.get("points", 0)
            
            # Display statistics
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Difficulty Distribution:**")
                for diff, count in sorted(difficulties.items()):
                    emoji = {"easy": "🟢", "medium": "🟡", "hard": "🔴"}.get(diff, "⚪")
                    st.write(f"{emoji} {diff.title()}: {count}")
            
            with col2:
                st.write("**Stats:**")
                st.write(f"📝 Questions: {len(questions)}")
                st.write(f"⭐ Total Points: {total_points}")
                avg_points = total_points / len(questions) if questions else 0
                st.write(f"📊 Avg Points: {avg_points:.1f}")
            
            # Preview questions
            st.write("**Sample Questions:**")
            for q in questions[:3]:  # Show first 3
                st.caption(f"• {q['question']}")
            
            if len(questions) > 3:
                st.caption(f"... and {len(questions) - 3} more")
            
            # Quick play button
            if st.button(f"Play {name}", key=f"play_{name}"):
                st.session_state.selected_category = name
                st.switch_page("pages/1_🎮_Quiz.py")

else:
    st.warning("No categories found!")

import streamlit as st
import json
from pathlib import Path
import pandas as pd

st.set_page_config(page_title="Highscores - QuizMaster", page_icon="🏆")

DATA_DIR = Path(__file__).parent.parent / "data"
HIGHSCORES_FILE = DATA_DIR / "highscores.json"

def load_highscores():
    """Load highscores from JSON file."""
    if HIGHSCORES_FILE.exists():
        with open(HIGHSCORES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("scores", [])
    return []

st.title("🏆 Hall of Fame")

scores = load_highscores()

if scores:
    # Convert to DataFrame for nice display
    df = pd.DataFrame(scores)
    
    # Format the date column
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d %H:%M")
    
    # Rename columns for display
    df = df.rename(columns={
        "name": "Player",
        "score": "Score",
        "category": "Category",
        "correct_answers": "Correct",
        "total_questions": "Total",
        "date": "Date"
    })
    
    # Add rank column
    df.insert(0, "Rank", range(1, len(df) + 1))
    
    # Display with medals for top 3
    def add_medal(rank):
        medals = {1: "🥇", 2: "🥈", 3: "🥉"}
        return medals.get(rank, str(rank))
    
    df["Rank"] = df["Rank"].apply(add_medal)
    
    # Display as table
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
    
    # Statistics
    st.markdown("---")
    st.subheader("📊 Statistics")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Games", len(scores))
    with col2:
        avg_score = sum(s["score"] for s in scores) / len(scores)
        st.metric("Average Score", f"{avg_score:.0f}")
    with col3:
        top_score = max(s["score"] for s in scores)
        st.metric("Highest Score", top_score)

else:
    st.info("No highscores yet! Be the first to play!")
    
    if st.button("🎮 Play Now"):
        st.switch_page("Home.py")

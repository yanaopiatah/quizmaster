import streamlit as st
import json
import re
from pathlib import Path
from datetime import datetime

st.set_page_config(page_title="AI Quiz Generator - QuizMaster", page_icon="🤖")

# --- Data paths
DATA_DIR = Path(__file__).parent.parent / "data"
QUESTIONS_FILE = DATA_DIR / "questions.json"


def load_questions():
    if QUESTIONS_FILE.exists():
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"categories": {}}


def save_questions(data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(QUESTIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def generate_with_google_gemini(topic: str, difficulty: str, num_questions: int) -> list:
    """Generate quiz questions using Google Gemini API (free tier)."""
    try:
        import google.generativeai as genai
        
        api_key = st.session_state.get("google_api_key", "")
        if not api_key:
            st.error("Please enter your Google API key first")
            return []
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-pro")
        
        difficulty_desc = {
            "easy": "beginner-friendly, simple definitions and facts",
            "medium": "intermediate level, requires some knowledge",
            "hard": "advanced level, requires deep understanding"
        }
        
        prompt = f"""Generate exactly {num_questions} multiple-choice quiz questions about "{topic}" at {difficulty_desc.get(difficulty, 'medium')} level.

Return ONLY a valid JSON array, nothing else:
[
  {{"question": "Question text?", "options": ["Option A", "Option B", "Option C", "Option D"], "correct": 0}},
  {{"question": "Another question?", "options": ["Option A", "Option B", "Option C", "Option D"], "correct": 2}}
]

Requirements:
- "correct" must be 0-3 (index of correct answer)
- Each question MUST have exactly 4 options
- All options should be different and plausible
- Return valid JSON only, no markdown formatting"""

        response = model.generate_content(prompt, generation_config=genai.types.GenerationConfig(temperature=0.7))
        response_text = response.text.strip()
        
        # Extract JSON from response
        json_match = re.search(r'\[[\s\S]*\]', response_text)
        if not json_match:
            st.error("Could not parse response from Google Gemini")
            return []
        
        try:
            questions = json.loads(json_match.group())
        except json.JSONDecodeError as e:
            st.error(f"JSON parse error: {str(e)}")
            return []
        
        # Validate and add metadata
        valid_questions = []
        points_map = {"easy": 10, "medium": 15, "hard": 20}
        points = points_map.get(difficulty, 10)
        
        for q in questions:
            if isinstance(q, dict) and "question" in q and "options" in q and "correct" in q:
                if len(q.get("options", [])) == 4 and 0 <= q.get("correct", -1) <= 3:
                    valid_questions.append({
                        "question": str(q["question"]),
                        "options": [str(opt) for opt in q["options"]],
                        "correct": int(q["correct"]),
                        "difficulty": difficulty,
                        "points": points
                    })
        
        return valid_questions[:num_questions]
        
    except ImportError:
        st.error("Google AI library not installed. Install: `pip install google-generativeai`")
        return []
    except Exception as e:
        st.error(f"Google Gemini error: {str(e)}")
        return []


def generate_with_ollama(topic: str, difficulty: str, num_questions: int) -> list:
    """Generate quiz using Ollama (free, local AI)."""
    try:
        import requests
        
        # Check if Ollama is running
        try:
            requests.get("http://localhost:11434/api/tags", timeout=2)
        except:
            st.error("Ollama is not running. Please start it: `ollama serve` in terminal")
            return []
        
        difficulty_desc = {
            "easy": "beginner-friendly, simple definitions and facts",
            "medium": "intermediate level, requires some knowledge",
            "hard": "advanced level, requires deep understanding"
        }
        
        prompt = f"""Generate exactly {num_questions} multiple-choice quiz questions about "{topic}" at {difficulty_desc.get(difficulty, 'medium')} level.

Return ONLY a valid JSON array, no markdown:
[
  {{"question": "Question text?", "options": ["Option A", "Option B", "Option C", "Option D"], "correct": 0}},
  {{"question": "Another question?", "options": ["Option A", "Option B", "Option C", "Option D"], "correct": 2}}
]"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral",  # or llama2, neural-chat, etc.
                "prompt": prompt,
                "stream": False,
            },
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            response_text = result.get("response", "")
            
            # Extract JSON
            json_match = re.search(r'\[[\s\S]*\]', response_text)
            if not json_match:
                st.error("Could not parse Ollama response")
                return []
            
            try:
                questions = json.loads(json_match.group())
            except json.JSONDecodeError:
                st.error("JSON parse error from Ollama")
                return []
            
            # Validate and add metadata
            valid_questions = []
            points_map = {"easy": 10, "medium": 15, "hard": 20}
            points = points_map.get(difficulty, 10)
            
            for q in questions:
                if isinstance(q, dict) and "question" in q and "options" in q and "correct" in q:
                    if len(q.get("options", [])) == 4 and 0 <= q.get("correct", -1) <= 3:
                        valid_questions.append({
                            "question": str(q["question"]),
                            "options": [str(opt) for opt in q["options"]],
                            "correct": int(q["correct"]),
                            "difficulty": difficulty,
                            "points": points
                        })
            
            return valid_questions[:num_questions]
        else:
            st.error(f"Ollama error: {response.status_code}")
            return []
            
    except ImportError:
        st.error("Requests library not found. Install: `pip install requests`")
        return []
    except Exception as e:
        st.error(f"Ollama error: {str(e)}")
        return []


def generate_template_questions(topic: str, difficulty: str, num_questions: int) -> list:
    """Generate template questions (fallback if AI unavailable)."""
    templates = {
        "easy": [
            f"What is the basic definition of {topic}?",
            f"Which concept is directly related to {topic}?",
            f"What is a key characteristic of {topic}?",
            f"What is the primary purpose of {topic}?",
            f"Which statement best describes {topic}?"
        ],
        "medium": [
            f"How does {topic} function in practice?",
            f"What are the main components of {topic}?",
            f"Explain the relationship between X and {topic}",
            f"What are the key benefits of {topic}?",
            f"Which factor most influences {topic}?"
        ],
        "hard": [
            f"Analyze the implications of {topic} in modern context",
            f"What are the limitations of {topic}?",
            f"How does {topic} compare with alternative approaches?",
            f"What are advanced applications of {topic}?",
            f"Evaluate the criticisms of {topic}"
        ]
    }
    
    template_list = templates.get(difficulty, templates["medium"])
    points_map = {"easy": 10, "medium": 15, "hard": 20}
    points = points_map.get(difficulty, 10)
    
    questions = []
    for i in range(num_questions):
        template = template_list[i % len(template_list)]
        questions.append({
            "question": template,
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "correct": (i + 1) % 4,
            "difficulty": difficulty,
            "points": points
        })
    
    return questions


# ============================================================================
# UI SECTION
# ============================================================================

st.title("🤖 AI Quiz Generator")
st.markdown("Generate custom quiz questions using free AI!")

st.info("""
**Free AI Options:**
- **Google Gemini**: Requires free API key (get at https://aistudio.google.com/app/apikey)
- **Ollama**: Completely free & local, no internet needed
- **Template Generator**: Quick fallback option
""")

st.markdown("---")

# Tabs for different generation methods
tab1, tab2, tab3 = st.tabs(["Google Gemini", "Ollama (Local)", "Template"])

# ---- TAB 1: Google Gemini ----
with tab1:
    st.subheader("📡 Generate with Google Gemini (Free)")
    st.markdown("Get a free API key at: https://aistudio.google.com/app/apikey")
    
    api_key = st.text_input(
        "Google Gemini API Key",
        type="password",
        placeholder="Paste your free API key here",
        help="Get it free from https://aistudio.google.com/app/apikey"
    )
    
    if api_key:
        st.session_state.google_api_key = api_key
        st.success("✅ API Key saved to session")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        gemini_topic = st.text_input("Topic", placeholder="e.g., Python, Biology", key="gemini_topic")
    with col2:
        gemini_difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard"], key="gemini_difficulty")
    with col3:
        gemini_num = st.slider("Questions", 1, 10, 5, key="gemini_num")
    
    if st.button("🚀 Generate with Gemini", use_container_width=True, type="primary", key="gen_gemini"):
        if not api_key:
            st.error("Please enter your Google API key first!")
        elif not gemini_topic:
            st.error("Please enter a topic!")
        else:
            with st.spinner(f"Generating {gemini_num} questions..."):
                questions = generate_with_google_gemini(gemini_topic, gemini_difficulty, gemini_num)
            
            if questions:
                st.success(f"✅ Generated {len(questions)} questions!")
                st.session_state.generated_questions = questions
                st.session_state.generated_topic = gemini_topic

# ---- TAB 2: Ollama ----
with tab2:
    st.subheader("🖥️ Generate with Ollama (Local & Free)")
    st.markdown("""
    **Setup:**
    1. Download Ollama from https://ollama.ai
    2. Run in terminal: `ollama serve`
    3. In another terminal, pull a model: `ollama pull mistral` (or llama2, neural-chat)
    4. Come back here and generate!
    """)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        ollama_topic = st.text_input("Topic", placeholder="e.g., Python, Biology", key="ollama_topic")
    with col2:
        ollama_difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard"], key="ollama_difficulty")
    with col3:
        ollama_num = st.slider("Questions", 1, 10, 5, key="ollama_num")
    
    if st.button("🚀 Generate with Ollama", use_container_width=True, type="primary", key="gen_ollama"):
        if not ollama_topic:
            st.error("Please enter a topic!")
        else:
            with st.spinner("Connecting to Ollama and generating (this may take a minute)..."):
                questions = generate_with_ollama(ollama_topic, ollama_difficulty, ollama_num)
            
            if questions:
                st.success(f"✅ Generated {len(questions)} questions!")
                st.session_state.generated_questions = questions
                st.session_state.generated_topic = ollama_topic

# ---- TAB 3: Template ----
with tab3:
    st.subheader("📋 Generate with Templates (Quick Fallback)")
    st.markdown("Fast generation using predefined templates. Edit manually as needed!")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        template_topic = st.text_input("Topic", placeholder="e.g., Python, Biology", key="template_topic")
    with col2:
        template_difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard"], key="template_difficulty")
    with col3:
        template_num = st.slider("Questions", 1, 10, 5, key="template_num")
    
    if st.button("🚀 Generate with Templates", use_container_width=True, type="primary", key="gen_template"):
        if not template_topic:
            st.error("Please enter a topic!")
        else:
            questions = generate_template_questions(template_topic, template_difficulty, template_num)
            st.success(f"✅ Generated {len(questions)} questions!")
            st.session_state.generated_questions = questions
            st.session_state.generated_topic = template_topic

# ============================================================================
# DISPLAY & SAVE SECTION
# ============================================================================

st.markdown("---")

if "generated_questions" in st.session_state and st.session_state.generated_questions:
    questions = st.session_state.generated_questions
    topic = st.session_state.generated_topic
    
    st.subheader("📋 Preview Generated Questions")
    st.write(f"**Topic:** {topic} | **Questions:** {len(questions)}")
    
    for i, q in enumerate(questions, 1):
        with st.expander(f"**Q{i}:** {q['question'][:60]}...", expanded=(i==1)):
            st.write(f"**Question:** {q['question']}")
            st.write("**Options:**")
            for j, option in enumerate(q['options']):
                correct_mark = " ✓ (CORRECT)" if j == q['correct'] else ""
                st.write(f"  {chr(65+j)}. {option}{correct_mark}")
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Difficulty:** {q['difficulty']}")
            with col2:
                st.write(f"**Points:** {q['points']}")
    
    st.markdown("---")
    
    # Save options
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("💾 Save Questions", use_container_width=True, type="primary"):
            data = load_questions()
            category_name = topic
            
            # Get max ID
            all_ids = []
            for cat_questions in data.get("categories", {}).values():
                all_ids.extend([q.get("id", 0) for q in cat_questions])
            max_id = max(all_ids) if all_ids else 0
            
            # Add IDs to new questions
            for idx, q in enumerate(questions, 1):
                q["id"] = max_id + idx
            
            # Save or append
            if category_name in data.get("categories", {}):
                data["categories"][category_name].extend(questions)
                st.info(f"Appended to existing category '{category_name}'")
            else:
                data.setdefault("categories", {})
                data["categories"][category_name] = questions
                st.info(f"Created new category '{category_name}'")
            
            save_questions(data)
            st.success(f"✅ Saved {len(questions)} questions!")
            st.balloons()
    
    with col2:
        if st.button("▶️ Play Now", use_container_width=True, type="secondary"):
            st.session_state["questions"] = questions.copy()
            st.session_state["game_active"] = True
            st.session_state["current_question_index"] = 0
            st.session_state["score"] = 0
            st.session_state["correct_answers"] = 0
            st.session_state["answered_current"] = False
            st.session_state["selected_answer"] = None
            st.session_state["show_result"] = False
            st.session_state.setdefault("player_name", "Player")
            st.session_state["selected_category"] = topic
            st.switch_page("pages/1_🎮_Quiz.py")

else:
    st.info("👆 Use the tabs above to generate questions!")

# ============================================================================
# STATS SECTION
# ============================================================================

st.markdown("---")
st.subheader("📊 Quiz Statistics")

data = load_questions()
categories = data.get("categories", {})

if categories:
    total_questions = sum(len(questions) for questions in categories.values())
    st.metric("Total Questions", total_questions)
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Categories:**")
        for cat, cat_questions in categories.items():
            st.write(f"• {cat}: {len(cat_questions)} questions")
    
    with col2:
        st.write("**Difficulty Distribution:**")
        difficulty_counts = {}
        for cat_questions in categories.values():
            for q in cat_questions:
                diff = q.get("difficulty", "unknown")
                difficulty_counts[diff] = difficulty_counts.get(diff, 0) + 1
        
        for diff in ["easy", "medium", "hard"]:
            count = difficulty_counts.get(diff, 0)
            emoji = {"easy": "🟢", "medium": "🟡", "hard": "🔴"}.get(diff, "⚪")
            st.write(f"{emoji} {diff.title()}: {count}")
else:
    st.info("No questions yet. Generate some to get started!")

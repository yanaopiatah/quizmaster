# 🤖 AI Quiz Generator - User Guide

Your new AI Generator script is completely rewritten and working! Here are your **FREE** options:

---

## **Option 1: Google Gemini (Recommended - Easiest)**

### Setup (1 minute)
1. Go to: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key
4. Paste it into the app when prompted

### Features
- ✅ Free tier (very generous limits)
- ✅ Fast generation (5-10 seconds)
- ✅ Best quality questions
- ✅ No installation needed beyond pip

### How to Use
1. Open the app and go to "🤖 AI Generator"
2. Click the **"Google Gemini"** tab
3. Paste your API key
4. Enter topic, difficulty, and number of questions
5. Click "Generate with Gemini"
6. Review and save!

---

## **Option 2: Ollama (Local & Private)**

### Setup (5-10 minutes)
1. Download Ollama: https://ollama.ai
2. Install and open it
3. Run in terminal:
   ```bash
   ollama serve
   ```
4. In another terminal, pull a model:
   ```bash
   ollama pull mistral
   ```
   (or `ollama pull llama2` or `ollama pull neural-chat`)

### Features
- ✅ 100% free and local
- ✅ Completely private (no internet after setup)
- ✅ Works offline
- ✅ No API key needed

### How to Use
1. Make sure Ollama is running (`ollama serve` in terminal)
2. Open the app and go to "🤖 AI Generator"
3. Click the **"Ollama (Local)"** tab
4. Enter topic, difficulty, and number of questions
5. Click "Generate with Ollama"
6. Wait 30-60 seconds for generation
7. Review and save!

---

## **Option 3: Template Generator (Quick Fallback)**

### Setup
- No setup needed!

### Features
- ✅ Instant generation
- ✅ No internet/API needed
- ✅ Great for quick testing

### How to Use
1. Open the app and go to "🤖 AI Generator"
2. Click the **"Template"** tab
3. Enter topic and difficulty
4. Click "Generate with Templates"
5. Questions are generated immediately

---

## **Next Steps**

1. **Install the package** (if not done):
   ```bash
   pip install google-generativeai
   ```

2. **Choose your method above** and follow the setup

3. **Run the app**:
   ```bash
   streamlit run Home.py
   ```

4. **Navigate to "🤖 AI Generator"** in the sidebar

5. **Generate questions** and start playing!

---

## **Troubleshooting**

### "API Key not working"
- Make sure you copied the FULL key from https://aistudio.google.com/app/apikey
- Try regenerating a new key

### "Ollama connection failed"
- Make sure you ran `ollama serve` in terminal
- Try running `ollama pull mistral` again
- Check if port 11434 is available

### "Questions look weird"
- Use the Template generator as fallback
- Try a different topic that's more specific
- Try "medium" difficulty

---

## **Features**

✨ **Fully Working**:
- ✅ Generate up to 10 questions at once
- ✅ Choose difficulty level (easy/medium/hard)
- ✅ Preview before saving
- ✅ Save to any category
- ✅ Play immediately after generation
- ✅ Proper question validation
- ✅ Points assigned by difficulty

---

Enjoy! 🎉

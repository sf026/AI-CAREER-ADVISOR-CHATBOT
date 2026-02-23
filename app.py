import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from services.gemini_service import GeminiService
from services.memory_manager import MemoryManager
from prompts.prompt_templates import build_prompt

st.set_page_config(page_title="AI Career Advisor", layout="wide")

st.title("🎓 AI Career Advisor Chatbot")
st.markdown("### Your Personal AI Career Navigator 🚀")
st.divider()

if "memory" not in st.session_state:
    st.session_state.memory = MemoryManager()

if "gemini" not in st.session_state:
    st.session_state.gemini = GeminiService()

with st.sidebar:
    st.header("About")
    st.write("AI Career Advisor powered by Gemini 2.5 Flash")
    if st.button("Clear Chat"):
        st.session_state.memory.clear_memory()
        st.rerun()

# Display history
for msg in st.session_state.memory.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Handle input
user_input = st.chat_input("Ask your career question...")

if user_input:

    
    BLOCKED_KEYWORDS = ["politics", "religion", "hack", "illegal", "violence"]

    if any(word in user_input.lower() for word in BLOCKED_KEYWORDS):
        st.warning("⚠ This chatbot only provides career-related guidance.")
        st.stop()

    st.session_state.memory.add_message("User", user_input)

    context = st.session_state.memory.get_formatted_history()
    prompt = build_prompt(user_input, context)

    with st.spinner("Analyzing your career path..."):
        response = st.session_state.gemini.generate_response(prompt)

    st.session_state.memory.add_message("Assistant", response)
    st.rerun()
import streamlit as st
from llm_helper import get_llm
import os
from dotenv import load_dotenv
from datetime import datetime
import json
try:
    import PyPDF2
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False

# Load all API keys
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Strip AI - AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []
if "processed_file_keys" not in st.session_state:
    st.session_state.processed_file_keys = set()
if "admin_mode" not in st.session_state:
    st.session_state.admin_mode = False
if "messages" not in st.session_state:
    st.session_state.messages = []
if "search_history" not in st.session_state:
    st.session_state.search_history = []
if "active_section" not in st.session_state:
    st.session_state.active_section = "chat"
if "settings" not in st.session_state:
    st.session_state.settings = {
        "response_length": "Medium",
        "include_examples": True,
        "data_format": "Structured",
        "include_bullet_points": True,
        "temperature": 0.7,
        "max_tokens": 1024,
        "output_language": "English"
    }
if "chat_sessions" not in st.session_state:
    st.session_state.chat_sessions = {}
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = "chat_1"

# Dark theme styling
st.markdown("""
<style>
    :root {
        --dark-bg: #1e1e2e;
        --darker-bg: #161622;
        --card-bg: #25253d;
        --primary: #4a6cf7;
        --secondary: #64748b;
        --accent: #8b5cf6;
        --text-primary: #ffffff;
        --text-secondary: #a0a0b0;
        --border: #3a3a5a;
        --user-msg: #4a6cf7;
        --ai-msg: #25253d;
        --admin: #ff6b6b;
    }
    .stApp { background: var(--dark-bg); }
    section[data-testid="stSidebar"] { background: var(--darker-bg); border-right: 1px solid var(--border); }
    .sidebar-header { color: var(--text-primary); font-size: 1.3rem; font-weight: 600; padding: 10px 0; margin-bottom: 10px; }
    .admin-badge { color: var(--admin); font-size: 0.8rem; text-align: center; margin-bottom: 15px; }
    .main-header { color: var(--text-primary); font-size: 2.5rem; font-weight: 700; margin-bottom: 10px; text-align: center; }
    .greeting-text { color: var(--text-secondary); font-size: 1.2rem; text-align: center; margin-bottom: 30px; }
    .user-message { background: var(--user-msg); color: white; padding: 12px 16px; border-radius: 18px 4px 18px 18px; margin: 10px 0; display: inline-block; max-width: 70%; float: right; clear: both; font-size: 14px; }
    .ai-message { background: var(--ai-msg); color: var(--text-primary); padding: 12px 16px; border-radius: 4px 18px 18px 18px; margin: 10px 0; display: inline-block; max-width: 70%; float: left; clear: both; font-size: 14px; border: 1px solid var(--border); }
    .center-content { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 60vh; }
</style>
""", unsafe_allow_html=True)

# Get current time for greeting
current_hour = datetime.now().hour
if current_hour < 12:
    greeting = "Good Morning"
elif current_hour < 17:
    greeting = "Good Afternoon"
else:
    greeting = "Good Evening"

# Sidebar
with st.sidebar:
    st.markdown("<div class='sidebar-header'>Strip AI</div>", unsafe_allow_html=True)
    st.markdown("<div class='admin-badge'>Admin: Khanish Erigidindla</div>", unsafe_allow_html=True)
    
    if st.button("✨ New Chat", key="new_chat", type="primary", use_container_width=True):
        if st.session_state.messages:
            st.session_state.chat_sessions[st.session_state.current_chat_id] = st.session_state.messages.copy()
        st.session_state.messages = []
        st.session_state.uploaded_files = []
        st.session_state.processed_file_keys = set()
        st.session_state.current_chat_id = f"chat_{len(st.session_state.chat_sessions) + 2}"
        st.session_state.active_section = "chat"
        st.rerun()
    
    st.markdown("---")
    
    if st.button("📚 History", key="nav_history", use_container_width=True):
        st.session_state.active_section = "history"
    
    if st.button("⚙️ Settings", key="nav_settings", use_container_width=True):
        st.session_state.active_section = "settings"
    
    if st.button("❓ Help & Support", key="nav_help", use_container_width=True):
        st.session_state.active_section = "help"
    
    if st.button("ℹ️ About Strip AI", key="nav_about", use_container_width=True):
        st.session_state.active_section = "about"
    
    st.markdown("---")
    
    if st.button("📊 Analytics", key="nav_analytics", use_container_width=True):
        st.session_state.active_section = "analytics"
    
    if st.button("🏷️ Tags", key="nav_tags", use_container_width=True):
        st.session_state.active_section = "tags"
    
    if st.button("⭐ Favorites", key="nav_favorites", use_container_width=True):
        st.session_state.active_section = "favorites"
    
    st.markdown("---")
    
    st.session_state.admin_mode = st.checkbox("Admin Mode", value=st.session_state.admin_mode)
    
    if st.button("🗑️ Clear Conversation", key="clear_chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.uploaded_files = []
        st.session_state.processed_file_keys = set()
        st.success("Conversation cleared!")

# Section functions
def show_analytics():
    st.markdown("<h2 style='color: #fff;'>📊 Analytics</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #a0a0b0;'>View your interaction statistics</p>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Conversations", len(st.session_state.search_history))
    with col2:
        st.metric("Active Sessions", len(st.session_state.chat_sessions))
    with col3:
        st.metric("Files Uploaded", len(st.session_state.uploaded_files))

def show_tags():
    st.markdown("<h2 style='color: #fff;'>🏷️ Tags</h2>", unsafe_allow_html=True)
    tag = st.text_input("Add a tag", placeholder="Enter tag...")
    if st.button("Add Tag"):
        if tag:
            st.success(f"Tag '{tag}' added!")

def show_favorites():
    st.markdown("<h2 style='color: #fff;'>⭐ Favorites</h2>", unsafe_allow_html=True)
    for i, msg in enumerate(st.session_state.messages):
        if msg.get("favorite"):
            st.markdown(f"<div class='ai-message'>{msg['content']}</div>", unsafe_allow_html=True)

def show_history():
    st.markdown("<h2 style='color: #fff;'>📚 History</h2>", unsafe_allow_html=True)
    if not st.session_state.search_history:
        st.markdown("<p style='color: #a0a0b0;'>No history yet. Start chatting!</p>", unsafe_allow_html=True)
    else:
        for idx, item in enumerate(reversed(st.session_state.search_history)):
            if st.button(
                f"{item['query'][:45]}..." if len(item['query']) > 45 else item['query'],
                key=f"hist_{idx}",
                use_container_width=True
            ):
                st.session_state.messages = [item]
                st.session_state.active_section = "chat"
                st.rerun()

def show_settings():
    st.markdown("<h2 style='color: #fff;'>⚙️ Settings</h2>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.settings["response_length"] = st.selectbox(
            "Response Length", ["Short", "Medium", "Long", "Detailed"], key="resp_len"
        )
    with col2:
        st.session_state.settings["data_format"] = st.selectbox(
            "Data Format", ["Structured", "Bullet Points", "Paragraph", "JSON", "Markdown"], key="data_fmt"
        )
    
    st.session_state.settings["temperature"] = st.slider(
        "Temperature", 0.0, 1.0, st.session_state.settings.get("temperature", 0.7), 0.1, key="temp"
    )
    
    if st.button("Save Settings", use_container_width=True):
        st.success("Settings saved!")
        st.session_state.active_section = "chat"
        st.rerun()

def show_help():
    st.markdown("<h2 style='color: #fff;'>❓ Help & Support</h2>", unsafe_allow_html=True)
    st.markdown("""
    <div style='color: #a0a0b0;'>
        <h3 style='color: #fff;'>How to Use Strip AI</h3>
        <ul>
            <li>Be specific in your queries</li>
            <li>Use Settings to customize format</li>
            <li>Upload files for context</li>
            <li>Use voice input for accessibility</li>
        </ul>
        <h3 style='color: #fff;'>Tech Stack</h3>
        <ul>
            <li>Streamlit - Web Framework</li>
            <li>LangChain - AI Orchestration</li>
            <li>Groq LLM - Language Model</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Name", placeholder="Your name")
    with col2:
        email = st.text_input("Email", placeholder="Your email")
    msg = st.text_area("Message", placeholder="How can we help?")
    
    if st.button("Send Message"):
        if name and email and msg:
            st.success("Message sent!")

def show_about():
    st.markdown("<h2 style='color: #fff;'>ℹ️ About Strip AI</h2>", unsafe_allow_html=True)
    st.markdown("""
    <div style='color: #a0a0b0;'>
        <h3 style='color: #fff;'>What is Agentic AI?</h3>
        <p>Agentic AI builds autonomous agents that work for you. Think of it as AI that doesn't just respond - it understands, plans, and acts.</p>
        <h3 style='color: #fff;'>Real-World Example</h3>
        <p>AutoGPT and BabyAGI are Agentic AI that can research, write, and execute tasks autonomously.</p>
        <h3 style='color: #fff;'>Project Lead</h3>
        <p>Khanish Erigidindla | Version v1.0.0</p>
    </div>
    """, unsafe_allow_html=True)

def generate_ai_response(user_input):
    format_instruction = ""
    if st.session_state.settings["data_format"] == "Bullet Points":
        format_instruction = "Format with bullet points."
    elif st.session_state.settings["data_format"] == "JSON":
        format_instruction = "Provide valid JSON response."
    elif st.session_state.settings["data_format"] == "Markdown":
        format_instruction = "Format with proper Markdown."
    
    length_instruction = ""
    if st.session_state.settings["response_length"] == "Short":
        length_instruction = "Keep response concise."
    elif st.session_state.settings["response_length"] == "Detailed":
        length_instruction = "Provide extensive, thorough response."
    
    file_context = ""
    if st.session_state.uploaded_files:
        file_context = "\n\nFile Context:\n"
        for f in st.session_state.uploaded_files[:3]:
            file_context += f"\n{f['name']}:\n{f['content'][:500]}\n"
    
    prompt = f"""
    You are a helpful AI assistant.
    Query: "{user_input}"
    Format: {format_instruction}
    Length: {length_instruction}
    {file_context}
    Provide comprehensive response.
    """
    
    try:
        llm = get_llm(
            temperature=st.session_state.settings.get("temperature", 0.7),
            max_tokens=st.session_state.settings.get("max_tokens", 1024)
        )
        return llm.invoke(prompt).content
    except Exception as e:
        return f"Error: {str(e)}"

# Main interface
if st.session_state.active_section == "analytics":
    show_analytics()
elif st.session_state.active_section == "tags":
    show_tags()
elif st.session_state.active_section == "favorites":
    show_favorites()
elif st.session_state.active_section == "history":
    show_history()
elif st.session_state.active_section == "settings":
    show_settings()
elif st.session_state.active_section == "help":
    show_help()
elif st.session_state.active_section == "about":
    show_about()
else:
    # Chat interface
    if not st.session_state.messages:
        st.markdown(f"""
        <div class='center-content'>
            <h1 class='main-header'>🤖 Strip AI</h1>
            <p class='greeting-text'>{greeting}, Khanish!</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("<h1 class='main-header'>🤖 Strip AI</h1>", unsafe_allow_html=True)
    
    # Display messages
    for msg in st.session_state.messages:
        css_class = 'user-message' if msg["role"] == "user" else 'ai-message'
        st.markdown(f"<div class='{css_class}'>{msg['content']}</div>", unsafe_allow_html=True)
    
    # Input bar
    col1, col2, col3 = st.columns([1, 8, 1])
    
    with col1:
        uploaded_file = st.file_uploader("📎", type=["txt", "json", "csv", "pdf", "png", "jpg"], label_visibility="collapsed")
    
    with col2:
        prompt = st.text_input("Ask me anything...", key="chat_input", label_visibility="collapsed", placeholder="Ask me anything...")
    
    with col3:
        voice_clicked = st.button("🎙️", key="voice_btn", help="Voice Input")
    
    # Process file upload ONCE
    if uploaded_file and f"{uploaded_file.name}_{uploaded_file.size}" not in st.session_state.processed_file_keys:
        file_key = f"{uploaded_file.name}_{uploaded_file.size}"
        try:
            content = uploaded_file.read()
            if uploaded_file.type == "application/json":
                content = json.loads(content.decode("utf-8"))
                text = f"[JSON: {uploaded_file.name}] {str(content)[:500]}"
            elif uploaded_file.type == "application/pdf" and PDF_SUPPORT:
                import io
                text = ""
                for page in PyPDF2.PdfReader(io.BytesIO(content)).pages:
                    text += page.extract_text() or ""
                text = text[:2000]
            else:
                text = content.decode("utf-8", errors="ignore")[:1000]
            
            st.session_state.uploaded_files.append({"name": uploaded_file.name, "content": text})
            st.session_state.processed_file_keys.add(file_key)
            st.success(f"File '{uploaded_file.name}' processed!")
        except Exception as e:
            st.error(f"Error: {str(e)}")
    
    # Voice info (one-time display)
    if voice_clicked:
        st.info("🎤 Speak into your microphone. Uses browser speech recognition.")
    
    # Process prompt ONCE
    if prompt and not any(m.get("prompt_key") == prompt for m in st.session_state.messages):
        st.session_state.messages.append({"role": "user", "content": prompt, "prompt_key": prompt})
        with st.spinner("Generating..."):
            response = generate_ai_response(prompt)
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
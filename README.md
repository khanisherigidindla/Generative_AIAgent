<<<<<<< HEAD
# Strip AI - Agentic AI Assistant

🤖 **A Hybrid AI Application combining Generative AI with Agentic AI capabilities to save your time, effort, and energy.**

![Strip AI](Strip_AI_PIC.png)

## Table of Contents
- [Project Classification](#project-classification)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Setup Instructions](#setup-instructions)
- [Project Structure](#project-structure)

## 🔬 Project Classification

### 🎯 Hybrid: Generative AI + Agentic AI

This project is a **Hybrid AI System** that combines the best of both worlds:

| Aspect | Technology | Description |
|--------|------------|-------------|
| **Foundation** | Generative AI | Uses Groq LLM (Llama 3.3-70B) for text generation |
| **Enhancement** | Agentic AI | Adds memory, context, planning, and tool integration |

**Why Hybrid?**
- Not fully autonomous like AutoGPT (no self-executing agents)
- More than basic Gen AI (has memory, file context, planning)
- Can evolve into full Agentic AI with additional development

**Current Architecture:**
```
User Query → [Context + Uploaded Files + Settings] → LLM Prompt → Generated Response
```

## Tech Stack

| Technology | Purpose | Why We Use It |
|------------|---------|---------------|
| **Streamlit** | Web Framework | Build interactive AI apps in pure Python with real-time UI updates |
| **LangChain** | AI Orchestration | Connect prompts, memory, and tools seamlessly for complex AI workflows |
| **Groq LLM (Llama 3.3-70B)** | Language Model | Lightning-fast inference with high-performance models |
| **PyPDF2** | PDF Processing | Extract text from PDF documents for AI analysis |

### Why LangChain?
LangChain is essential because it lets you:
- Chain prompts together for complex reasoning
- Maintain conversation memory across sessions  
- Integrate external tools and APIs
- Handle document processing and embeddings

## Features

### 🎯 Core Features
- **Smart Conversations** - Multi-turn chat with context retention
- **File Intelligence** 📎 - Upload PDFs, JSON, CSV, and analyze content
- **Voice Input** 🎙️ - Speak your queries using browser speech recognition
- **Customizable Output** - Get responses in JSON, Markdown, or Bullet Points

### 🧰 Productivity Tools
- **History** - View and restore previous conversations
- **Favorites** ⭐ - Bookmark important AI responses
- **Tags** 🏷️ - Organize conversations by topic
- **Analytics** 📊 - Track your usage patterns

### ⚙️ Customization
- Adjust creativity (temperature)
- Control response length
- Choose output language (English, Spanish, French, German, Hindi)
- Admin mode toggle

## Setup Instructions

### 1. Get API Keys
The primary API key required is **Groq API Key**:
- Visit: https://console.groq.com/keys
- Create a free account and generate your API key

### 2. Configure Environment
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your GROQ_API_KEY
# GROQ_API_KEY=your_actual_api_key_here
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run main.py
```

Visit http://localhost:8501 in your browser.

## Project Structure

```
├── main.py              # Main Streamlit application
├── llm_helper.py        # LLM configuration and helper functions
├── post_generator.py    # Image generation functionality
├── few_shot.py          # Few-shot examples for prompt engineering
├── preprocess.py        # Data preprocessing utilities
├── .env.example         # Environment template (safe for GitHub)
├── requirements.txt       # Python dependencies
├── README.md            # Project documentation
├── PROJECT_DOCUMENTATION.md # LinkedIn video script
└── data/
    ├── raw_posts.json   # Raw data
    └── processed_posts.json # Processed data
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | ✅ Yes | Primary API key for Groq LLM |
| `GEMINI_API_KEY` | - | Backup API key (optional) |
| `OPENAI_API_KEY` | - | Backup API key (optional) |
| `OPENROUTER_API_KEY` | - | Backup API key (optional) |

## Admin Information
**Project Lead:** Khanish Erigidindla  
**Version:** v1.0.0  
**Support:** support@stripai.com

---

> **Note:** The `.env` file is already in `.gitignore` and contains no real API keys. Only `.env.example` is tracked in the repository.

## License
MIT License - Commercial use prohibited without prior written permission.
=======
# Generative_AIAgent
>>>>>>> origin/main

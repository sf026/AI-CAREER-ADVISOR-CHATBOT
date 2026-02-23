# 🎓 AI Career Advisor Chatbot (Production-Ready GenAI Application)

##  Project Overview

The **AI Career Advisor Chatbot** is a domain-specific, production-ready conversational AI application built using the **Google Gemini GenAI API**.
The system provides intelligent, structured, and personalized career guidance through contextual multi-turn conversations.

This project simulates a **real-world Generative AI production system**, implementing clean architecture, advanced prompt engineering, conversation memory, and deployment-ready infrastructure.

---

##  Key Features

*  Gemini GenAI API Integration
*  Domain-Specific Career Guidance
*  Multi-Turn Conversation Memory
*  Advanced Prompt Engineering
*  Structured AI Responses
*  Streamlit Chat Interface
*  Secure API Key Management (.env)
*  Logging & Exception Handling
*  Safety Guardrails Implementation
*  Modular Production Architecture
*  AWS EC2 Deployment Ready

---

##  System Architecture

```
User
   ↓
Streamlit UI
   ↓
Backend Service Layer
   ↓
Prompt Engineering Module
   ↓
Gemini GenAI API
   ↓
Response Processing
   ↓
UI Rendering
```

---

##  Project Structure

```
career_chatbot_project/
│
├── app.py
├── requirements.txt
├── README.md
├── .env (not uploaded)
│
├── config/
│   └── settings.py
│
├── services/
│   ├── gemini_service.py
│   └── memory_manager.py
│
├── prompts/
│   └── prompt_templates.py
│
├── utils/
│   ├── logger.py
│   └── helpers.py
│
└── logs/
```

---

##  Tech Stack

* **Python 3.11**
* **Google Gemini GenAI API**
* **Streamlit**
* **AWS EC2 (Deployment Ready)**
* **python-dotenv**
* **Logging Module**

---

##  Gemini API Setup

1. Generate API key from Google AI Studio:

https://aistudio.google.com/

2. Create a `.env` file in project root:

```
GOOGLE_API_KEY=your_api_key_here
MODEL_NAME=gemini-2.5-flash
```

 Never upload `.env` to GitHub.

---

##  Local Setup Instructions

### 1️ Clone Repository

```
git clone https://github.com/YOUR-USERNAME/ai-career-advisor-chatbot.git
cd ai-career-advisor-chatbot
```

### 2️ Install Dependencies

```
pip install -r requirements.txt
```

### 3️ Run Application

```
streamlit run app.py
```

Open browser:

```
http://localhost:8501
```

---

##  Prompt Engineering Strategy

The chatbot uses advanced prompt engineering techniques:

* Role-based system instructions
* Domain-restricted responses
* Structured output formatting
* Safety constraints
* Context injection using conversation history

---

##  Multi-Turn Conversation Memory

* Session-based memory using Streamlit session state
* Maintains conversation context
* Token optimization by limiting message history
* Enables contextual follow-up questions

---

##  Security Best Practices

* API keys stored using environment variables
* `.env` excluded via `.gitignore`
* Modular backend separation
* Exception handling and logging
* Application-level safety guardrails

---

##  AWS EC2 Deployment

The application is designed for cloud deployment using AWS EC2:

* Public IP accessibility
* Port exposure (8501)
* Environment variable configuration
* Background execution support

 Deployment pending AWS account verification approval.

---



##  Future Improvements

* Persistent database memory
* User authentication system
* Docker containerization
* CI/CD pipeline
* Model response analytics
* Personalized career profiles

---

##  Author

**Shifa Fatima**
AI / GenAI Developer Intern

---

##  License

This project is developed for educational and internship demonstration purposes.

# 🤖 Personal AI Assistant — Noman Nawaz (LangGraph AI Agent)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20Workflow-1C3C3C?logo=langchain&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Tools%20%26%20Memory-1C3C3C?logo=langchain&logoColor=white)
![Tavily](https://img.shields.io/badge/Tavily-Real--Time%20Search-FF6F00)
![Wikipedia](https://img.shields.io/badge/Wikipedia-Knowledge%20Base-000000?logo=wikipedia&logoColor=white)
![Streaming](https://img.shields.io/badge/Streaming-Enabled-00C853)

An intelligent, tool-enabled, and stateful **Personal AI Assistant** engineered with **LangGraph** and **LangChain**. Designed around a cyclic agentic workflow, it autonomously decides when to invoke external tools, retains conversation memory across multi-turn sessions, and streams personalized responses in real time.

---

## 🏷️ Technical Stack

Python | LangGraph | LangChain | Tavily Search API | Wikipedia API | Conversation Memory (Checkpointer) | Real-Time Streaming | Custom System Prompt

---

## 📌 Executive Overview

This repository hosts **Noman's AI Assistant**, developed by **Noman Nawaz**, a Software Engineering student at Foundation University Islamabad.

Moving beyond basic stateless chatbots, this project implements a graph-based **AI Agent Workflow** using **LangGraph**. It combines real-time web retrieval, accurate mathematical evaluation, encyclopedic lookup, and live date/time awareness—guided by a personalized system persona tailored to AI Research, Agentic Workflows, and Software Engineering.

---

## 🚀 Key Features

### 🧠 Stateful Agent Workflow (LangGraph)

- Built with a cyclic **StateGraph** architecture (`agent` ↔ `tools`) that enables iterative reasoning, tool routing, and multi-step execution.

### 🧰 Mandatory Integrated Tools (All 4)

- **Tavily Search:** Fetches real-time, up-to-date information from the internet for live queries and recent developments.
- **Calculator:** Evaluates mathematical expressions and performs accurate multi-step computations.
- **Wikipedia:** Retrieves structured background knowledge on concepts, historical events, people, and technical topics.
- **Date & Time Tool:** Provides accurate current date, time, and day information for time-sensitive requests.

### 💬 Persistent Conversation Memory

- Uses LangGraph checkpointing/memory to retain previous turns, context, and ongoing discussion topics across the session.

### ⚡ Real-Time Streaming

- Streams tokens and intermediate tool-call updates live for an interactive, low-latency user experience.

### 🎯 Personalized System Persona

- Driven by a custom **System Message** that shapes the assistant's tone, expertise, and behavior around **Noman Nawaz's** interests in **AI Development, Agentic AI Systems, RAG Workflows, and Full-Stack Engineering**.

---

## 🏗️ Repository Structure

```text
Personal-AI-Assistant/
├── app.py / main.py          # Entry point and interactive streaming chat interface
├── agent/
│   ├── graph.py              # LangGraph StateGraph workflow & memory checkpointer
│   ├── prompts.py            # Personalized system message defining assistant behavior
│   └── tools.py              # Tool definitions (Tavily, Calculator, Wikipedia, Date & Time)
├── .env.example              # Template for API keys (LLM & Tavily)
├── .gitignore                # Git exclusion rules (.env, __pycache__, venv)
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation

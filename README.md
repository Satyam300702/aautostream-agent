📌 Project Overview

This project implements a Conversational AI Agent for a fictional SaaS product AutoStream, which provides automated video editing tools for content creators.

The agent is designed to:

Understand user intent

Answer product and pricing questions using a local knowledge base (RAG)

Identify high-intent users

Collect lead details

Trigger a backend action (mock API) only when appropriate

This project demonstrates real-world agentic AI workflow, not just a chatbot.

🧠 Agent Capabilities
1️⃣ Intent Identification

The agent classifies user messages into:

Greeting

Product / Pricing Inquiry

High-Intent Lead (ready to sign up)

Intent detection is implemented using a simple rule-based text classification approach, which can later be replaced with ML/LLM-based classifiers.

2️⃣ RAG-Powered Knowledge Retrieval

The agent answers questions using a local JSON knowledge base that includes:

AutoStream pricing plans

Features

Company policies

This satisfies the Retrieval-Augmented Generation (RAG) requirement by retrieving relevant information before generating responses.

3️⃣ Lead Capture Tool Execution

When high intent is detected, the agent:

Collects Name

Collects Email

Collects Creator Platform

Only after all details are collected, it triggers the mock backend API:

mock_lead_capture(name, email, platform)


This simulates real SaaS lead-capture workflows.

🏗️ Project Architecture
autostream-agent/
│
├── main.py                  # Entry point
├── requirements.txt
├── README.md
│
├── agent/
│   ├── intent.py            # Intent detection
│   ├── rag.py               # RAG logic
│   ├── tools.py             # Lead capture tool
│   └── graph.py             # Conversation state
│
├── data/
│   └── knowledge_base.json  # Local knowledge base
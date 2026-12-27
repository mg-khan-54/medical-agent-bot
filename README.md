# medical-agent-bot

A medical AI chatbot design that answers questions from a medical reference PDF and uses web search when the PDF doesn't have enough information.

> **Status:** in development. The architecture below is the planned design.

## Architecture

![Medical AI Agent Chatbot architecture](docs/Medical%20AI%20Agent%20Architecture%20Infographic.png)

### How it works

1. The user asks a question by text, voice or image in the web page.
2. The FastAPI backend validates the request and manages the session.
3. The LangGraph agent searches the medical PDF content stored in Pinecone.
4. If that isn't enough, the agent searches the web with Tavily.
5. OpenAI generates an answer with sources and a medical safety disclaimer.

## Disclaimer

This project is for educational purposes only and is not a substitute for professional medical advice.

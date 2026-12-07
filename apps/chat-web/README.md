# Chat Web UI (Lesson 01)

Enterprise-style dark lab chat UI for LLM fundamentals.

## Features

- Chat conversation + streaming
- Model selector
- System prompt editor
- Temperature / max tokens
- Security Lab Mode (none / vulnerable / secure)
- Request ID, token usage, latency, tokens/sec
- Clear conversation

## Local development

```bash
cd apps/chat-web
npm install
npm run dev
```

Proxy defaults to `http://127.0.0.1:8000` for the Chat API.

## Build

```bash
npm run build
```

# Session 7 Task — Northstar Support Assistant v5: Streaming

## What This Adds

| Feature | Details |
|---------|---------|
| **LangGraph Streaming** | Live token output with `stream_mode="messages"` |
| **Multi-mode streaming** | Also shows `"updates"` per node and `"values"` full snapshots |
| **Stream-aware pipeline** | `handle_ticket_stream()` streams the agent reply token-by-token |
| **Tick-by-tick progress** | Each graph node completion prints immediately as it finishes |

## Evolution Table

| Session | What was added |
|---------|---------------|
| **2** | Structured output triage classification |
| **3** | Externalized YAML prompts + domain `@tool` functions |
| **4** | Multi-step tool workflows + enterprise middleware stack + HITL |
| **5** | RAG: semantic policy search with Qdrant vector store |
| **6** | Full LangGraph custom ReAct loop + cross-thread `InMemoryStore` |
| **7 (NOW)** | **LangGraph Streaming** — live token-by-token agent output |

## Run

```bash
cd session_7/Task
jupyter notebook session7taskcode.ipynb
```

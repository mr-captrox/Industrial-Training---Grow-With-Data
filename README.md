# 🚀 Grow with Data: Industrial Training Portfolio

Welcome to my central repository tracking my progress, learnings, and projects developed during my Industrial Training at **Grow with Data**.

This repository serves as a living portfolio documenting end-to-end LLM engineering — progressing from raw API calls and schema validation to multi-tool autonomous agents with stateful memory and security guardrails.

Each session is organized into:
- **`What_I_Learnt`**: Interactive notebooks and experiments exploring new concepts.
- **`Task`**: Practical, production-grade iterations of the core project: **Northstar Triage Assistant**.

---

## 🛠️ Tech Stack & Ecosystem

- **Languages:** Python 3.10+
- **Agent Orchestration & Memory:** LangChain, LangGraph (`InMemorySaver`)
- **Validation & Schemas:** Pydantic v2
- **Configuration & Prompts:** PyYAML
- **AI Models & Inference:**
  - Google Gemini API (`gemini-3.1-flash-lite`) via `google-genai` / `langchain-google-genai`
  - Local LLMs via Ollama (`llama3.2:3b`)
- **Observability & Tracing:** LangSmith
- **Development Environment:** Jupyter Notebooks

---

## 📚 Session Index

| Session | Topic / Focus | Core Project / Task | Status |
| :--- | :--- | :--- | :---: |
| **[Session 1](./Session_1)** | Introduction to LLMs, Tokenomics & API Integration | Foundation setup & environment configuration | ✅ Completed |
| **[Session 2](./Session_2)** | Prompt Engineering & Structured Outputs (v0) | [Northstar Triage Assistant v0](./Session_2/Task) | ✅ Completed |
| **[Session 3](./Session_3)** | LangChain Integration & Agent Tools (v1) | [Northstar Triage Assistant v1](./Session_3/Task) | ✅ Completed |
| **[Session 4](./Session_4)** | Tool Calling, Checkpoint Memory & Guardrails (v2) | [Northstar Triage Assistant v2](./Session_4/Task) | ✅ Completed |
| **[Session 5](./Session_5)** | Retrieval-Augmented Generation (RAG) & Vector DB (v3) | [Northstar Triage Assistant v3](./Session_5/Task) | ✅ Completed |
| **[Session 6](./session_6)** | Full LangGraph ReAct Loop & Cross-Thread Memory (v4) | [Northstar Triage Assistant v4](./session_6/Task) | ✅ Completed |
| **[Session 7](./session_7)** | LangGraph Streaming — live token output (v5) | [Northstar Triage Assistant v5](./session_7/Task) | ✅ Completed |

---

## 🌟 Flagship Project: Northstar Services Support Assistant

The centerpiece of this training is the progressive development of the **Northstar Support Assistant**, an enterprise SaaS customer support system that evolves with each session:

```mermaid
flowchart LR
    S2["Session 2\n**v0 — Raw API**\nGemini API + Pydantic\nBasic triage & reply"]
    S3["Session 3\n**v1 — LangChain**\ninit_chat_model\nAgent with 2 tools"]
    S4["Session 4\n**v2 — Tool Calling**\n5 tools + memory\nguardrails + HITL"]
    S5["Session 5\n**v3 — RAG & Vector DB**\n6 tools + Qdrant RAG\nDocling & Gemini Embed"]
    S6["Session 6\n**v4 — Full LangGraph**\nCustom ReAct loop\nCross-thread store"]
    S7["Session 7\n**v5 — Streaming**\nstream_mode=messages\nlive token output"]

    S2 --> S3 --> S4 --> S5 --> S6 --> S7
```

- **v0 (Session 2):** Pure Python + Google GenAI SDK. Enforces strict JSON categorization (`category`, `urgency`, `sentiment`, `need_human`, `summary`) and drafts empathetic replies with real-time token/cost accounting.
- **v1 (Session 3):** Standardized using LangChain's `init_chat_model`. Adds autonomous agent drafting using LangChain's `create_agent` with simulated domain tools (`lookup_account`, `get_knowledge_base_article`).
- **v2 (Session 4):** Full-stack agent featuring:
  - **5 Domain Tools:** `lookup_customer`, `list_invoices`, `check_refund_status`, `get_return_policy`, `issue_refund`.
  - **Conversational Memory:** Thread-isolated persistence via LangGraph `InMemorySaver`.
  - **Defense-in-Depth Middleware:** `policy_guard` (prompt injection defense), `ToolRetryMiddleware`, `ModelCallLimitMiddleware`, and `HumanInTheLoopMiddleware` for gated refund approval.
  - **Output Contracts:** `Resolution` schema guaranteeing audited tool usage.
- **v3 (Session 5):** Enterprise RAG integration featuring:
  - **6 Domain Tools:** Added `company_policy(query)` for dynamic semantic retrieval over corporate policy documents.
  - **Document Intelligence & Ingestion:** Deep PDF parsing (Docling vs PyMuPDF4LLM) and `RecursiveCharacterTextSplitter`.
  - **Vector Database:** Qdrant Cloud vector collection with Google Gemini (`gemini-embedding-2`) dense vector representations.
  - **Observability:** LangSmith `@traceable` decorators for end-to-end retrieval tracing.
- **v4 (Session 6):** Full custom LangGraph agent loop featuring:
  - **Custom ReAct loop** built with `StateGraph` (no more `create_agent` black-box).
  - **Cross-thread memory** — user preferences (name, plan, past issues) persist across sessions via `InMemoryStore`.
  - **Policy Guard node** — adversarial prompt detection as a dedicated graph node.
  - **Full LangSmith tracing** on every node execution.
- **v5 (Session 7):** Real-time streaming output featuring:
  - **`stream_mode="messages"`** — LLM tokens streamed live token-by-token.
  - **`stream_mode="updates"`** — per-node state diffs printed as each node completes.
  - **`stream_mode="values"`** — full state snapshots for debugging and progress display.
  - **Multi-mode streaming** — combine modes to get both tokens and node activity at once.

---

## 📁 Repository Structure

```text
Grow-With-Data-Training/
├── README.md
├── .gitignore
├── Session_1/
│   └── README.md
├── Session_2/
│   ├── What_I_Learnt/
│   │   ├── README.md
│   │   └── session2.ipynb
│   └── Task/
│       ├── README.md
│       ├── prompt.yml
│       └── session2taskcode.ipynb
├── Session_3/
│   ├── What_I_Learnt/
│   │   ├── README.md
│   │   └── session3.ipynb
│   └── Task/
│       ├── README.md
│       ├── prompt.yml
│       └── session3taskcode.ipynb
└── Session_4/
    ├── What_I_Learnt/
    │   ├── README.md
    │   ├── session4.ipynb
    │   ├── session4.py
    │   └── prac4.ipynb
    └── Task/
        ├── README.md
        ├── prompt.yml
        └── session4taskcode.ipynb
└── Session_5/
    ├── What_I_Learnt/
    │   ├── README.md
    │   └── session5.ipynb
    └── Task/
        ├── README.md
        ├── prompt.yml
        ├── session5taskcode.ipynb
        └── session5ipynbtask.ipynb
└── session_6/
    ├── What_I_Learnt/
    │   ├── README.md
    │   └── session6.ipynb
    └── Task/
        ├── README.md
        ├── prompt.yml
        └── session6taskcode.ipynb
└── session_7/
    ├── What_I_Learnt/
    │   ├── README.md
    │   ├── session7.ipynb
    │   ├── checkandstore.py
    │   └── a.py
    └── Task/
        ├── README.md
        ├── prompt.yml
        └── session7taskcode.ipynb
```

---

## 🚀 Getting Started Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mr-captrox/Industrial-Training---Grow-With-Data.git
   cd Industrial-Training---Grow-With-Data
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install pydantic pyyaml python-dotenv langchain langgraph langchain-google-genai google-genai langchain-ollama
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   LANGSMITH_TRACING=true
   LANGSMITH_API_KEY=your_langsmith_api_key_here
   ```

5. **Launch Jupyter Lab / Notebooks:**
   ```bash
   jupyter notebook
   ```

---
*Developed by [captrox](https://github.com/mr-captrox)*

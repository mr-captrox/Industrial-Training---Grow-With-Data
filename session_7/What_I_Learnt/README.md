# Session 7 — What I Learnt

## Topic: LangGraph Streaming

This session focused on how to stream output from LangGraph graphs instead of waiting for
a full `.invoke()` response. This is essential for building responsive, real-time applications.

---

## Key Concepts

### Three Streaming Modes

| Mode | Returns | Best for |
|------|---------|----------|
| `"updates"` | `{node_name: state_changes}` per node | Logging, debugging, progress bars |
| `"values"` | Full state snapshot after each node | Step-by-step inspection |
| `"messages"` | `(AIMessageChunk, metadata)` per token | Chat UIs, live typing effect |

```python
# updates mode — only the diff
for chunk in graph.stream(input, stream_mode="updates"):
    for node_name, changed in chunk.items():
        print(node_name, changed)

# values mode — full state each time
for snapshot in graph.stream(input, stream_mode="values"):
    print(snapshot)

# messages mode — token by token
for token, metadata in graph.stream(input, stream_mode="messages"):
    print(token.content, end="", flush=True)
```

### Combining modes

```python
for mode, data in graph.stream(input, stream_mode=["values", "updates"]):
    print(f"[{mode}]", data)
```

### MessagesState

Built-in TypedDict with an `Annotated[list, add_messages]` messages field — appends automatically
so you don't have to manage the list yourself.

---

## Practice files

- [`session7.ipynb`](./session7.ipynb) — All streaming modes + ticket triage practice graph
- [`checkandstore.ipynb`](./checkandstore.ipynb) — Notebook practice file
- [`task.py`](./task.py) — Ticket triage graph (TicketState, conditional routing)
- [`a.py`](./a.py) — Simple CustomerState graph with intent classification

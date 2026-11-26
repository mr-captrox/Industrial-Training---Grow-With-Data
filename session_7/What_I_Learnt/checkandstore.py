import operator
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

from langgraph.checkpoint.memory import MemorySaver
from langgraph.store.memory import MemoryStore


class state(TypedDict):
    newhobby:str
    
def hobby(state:state):
    l=len(state['message'])
    msg=f"Number of messeges {l}"
    return {"message":[msg]}

memory=MemorySaver()
builder=StateGraph(state)

builder.add_node("message",message)

builder.add_edge(START, "message")
builder.add_edge("message", END)



graph=builder.compile(checkpointer=memory)
cabhi={"configurable":{"thread_id":"a"}}
print(graph.invoke({"message":["hello","hi","hello"]},config=cabhi))
cabhi={"configurable":{"thread_id":"a"}}
print(graph.invoke({"message":["hello","hi","hello"]},config=cabhi))

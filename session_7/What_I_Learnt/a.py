from typing import TypedDict
from langgraph.graph import StateGraph,END
from IPython.display import display,Image

class CustomerState(TypedDict):
    msg: str
    intent: str
    confidence: float
    response: str
    
def classify_msg(message:str):
    message=message.lower()
    if "price" in message or "cost" in message:
        return "pricing query" ,0.9
    elif "return" in message:
        return "return query", 0.95
    else: return "unknown",0.3

def create_response(message:str,intent:str):
    if intent=="pricing query":
        return "Our product range from $10 to $100"
    elif intent == "return query":
        return "You can initiate a return in 30 days"
    else: return "Forwarding your problem to a human"


def classify_intent(state:CustomerState):
    intent, confidence = classify_msg(state['msg'])
    return {'intent':intent,'confidence':confidence}

def generate_response(state:CustomerState):
    return {'response':create_response(state['msg'],state['intent'])}

def human_review(state:CustomerState):
    return {'response':'human review required'}
    
def should_escalate(state:CustomerState):
    if state['confidence']<0.5:return 'escalate'
    else: return 'respond'

graph = StateGraph(CustomerState)
graph.add_node("classify_intent",classify_intent)
graph.add_node("generate_response",generate_response)
graph.add_node("human_review",human_review)
graph.set_entry_point('classify_intent')



graph.add_conditional_edges('classify_intent',should_escalate,{"respond": "generate_response", "escalate": "human_review"})
graph.add_edge('generate_response',END)
graph.add_edge('human_review',END)
workflow = graph.compile()



resutl=workflow.invoke({'msg':'What is the price of this product?'})
print(resutl)


res=workflow.invoke({'msg':'I want my money'})
print(res)

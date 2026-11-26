from typing import TypedDict
from langgraph.graph import StateGraph,END

class TicketState(TypedDict):
    ticket_content: str    
    category: str          
    confidence: float      
    urgency_level: str     
    routing_decision: str  
    metadata: dict         

def ticket_category(msg:str):
    msg=msg.lower()
    if "login" in msg or "signin" in msg:
        return "authentication",0.6
    elif "billing" in msg or "payment" in msg:
        return "billing", 0.7
    elif "feature" in msg or "add" in msg:
        return "Feature Request", 0.6
    else:
        return "General Inquiry", 0.3
 
def urgency_level(msg:str):
    msg=msg.lower()
    high=["critical","high","urgent","immediate"]
    medium=["need","want","help"]
    if any(keyword in msg for keyword in high):
        return "High"
    elif any(keyword in msg for keyword in medium):
        return "Medium"
    else: return "Low"

def assign_helper(category: str, urgency: str):
    if "billing" in category:
        return "Billing Team"
    elif "authentication" in category:
        return "Tech Team"
    else:
        return "General Team"

def classify_helper(state:TicketState):
    cat, conf = ticket_category(state['ticket_content'])
    return {'category': cat, 'confidence': conf}
def urgency_helper(state:TicketState):
    urgency_result = urgency_level(state['ticket_content'])
    return {'urgency_level': urgency_result}

def assignment_helper(state:TicketState):
    assign_result = assign_helper(state['category'], state['urgency_level'])
    return {'routing_decision': assign_result}

def manual_review(state:TicketState):
    return {'routing_decision':'manual review required'}

def should_assign(state:TicketState)->bool:
    if state["confidence"]>0.5 and state['urgency_level'] in ["High","Medium"]:
        return "Assign"
    else:
        return "Review"


graph=StateGraph(TicketState)
graph.add_node("classify_helper",classify_helper)
graph.add_node("urgency_helper",urgency_helper)
graph.add_node("assignment_helper",assignment_helper)
graph.add_node("manual_review",manual_review)
graph.set_entry_point('classify_helper')

graph.add_conditional_edges(
    "urgency_helper", 
    should_assign, 
    {"Assign": "assignment_helper", "Review": "manual_review"}
)
graph.add_edge("classify_helper","urgency_helper")
graph.add_edge("assignment_helper",END)
graph.add_edge("manual_review",END)



workflow=graph.compile()

ticket1='I am facing an issue with login. I cannot sign in. Please help me with this as it is urgent and critical for my work.'
workflow.invoke({"ticket_content":ticket1})
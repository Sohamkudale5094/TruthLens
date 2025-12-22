

from langgraph.graph import StateGraph, START, END
from src.langgraph.orchestration.agents import supervisor,generate_answer,fallback_agent,greeting_agent,question_rephrase
from src.langgraph.orchestration.state_schema import ChatState

from src.services.chat import ChatService

chat_service=ChatService()


graph = StateGraph(ChatState)


graph.add_node("supervisor", supervisor)
graph.add_node("answer", generate_answer)
graph.add_node("greeting", greeting_agent)
graph.add_node("fallback", fallback_agent)
graph.add_node("rephrase",question_rephrase )


graph.add_edge(START, "supervisor")


graph.add_conditional_edges(
    "supervisor",
    lambda state: state["route"],
    {
        "greeting_agent":"greeting",
        "rag_agent": "rephrase",
    }
)

graph.add_conditional_edges(
    "answer",
    lambda state: state["route"],
    {
        "END":END,
        "fallback_agent":"fallback"
    }
)



graph.add_edge("greeting", END)
graph.add_edge("fallback", END)
graph.add_edge("rephrase", "answer")

chat_graph = graph.compile()






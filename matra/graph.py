from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from matra.agents.runner import execute_department


class AgentState(TypedDict, total=False):
    department: str
    request: str
    status: str
    result: str


def orchestrator(state: AgentState):
    return {"department": state["department"]}


def specialist_team(state: AgentState):
    status, result = execute_department(state["department"], state["request"])
    return {"status": status, "result": result}


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("orchestrator", orchestrator)
    graph.add_node("specialist_team", specialist_team)
    graph.add_edge(START, "orchestrator")
    graph.add_edge("orchestrator", "specialist_team")
    graph.add_edge("specialist_team", END)
    return graph.compile()


matra_graph = build_graph()

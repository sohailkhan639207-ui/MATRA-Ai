from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from matra.config import OPENAI_API_KEY, MODEL_NAME
from matra.registry import DEPARTMENTS, READ_ONLY_POLICY


def execute_department(department: str, request: str) -> tuple[str, str]:
    if department not in DEPARTMENTS:
        return "blocked", f"Unknown department: {department}"
    if not OPENAI_API_KEY:
        return "blocked", "AI provider key is not configured. No agent output was fabricated."
    team = DEPARTMENTS[department]
    system = (
        "You are MATRA AI's " + team["label"] + " team. Specialist roles: " +
        ", ".join(team["agents"]) + ". " + READ_ONLY_POLICY +
        " Use only facts in the task. Clearly separate observed data, assumptions, missing evidence, "
        "risks, and recommended next steps. If no live API data is supplied, say so."
    )
    try:
        llm = ChatOpenAI(model=MODEL_NAME, temperature=0)
        answer = llm.invoke([SystemMessage(content=system), HumanMessage(content=request)])
        return "completed", str(answer.content)
    except Exception as exc:
        return "error", f"Provider error: {type(exc).__name__}: {exc}"

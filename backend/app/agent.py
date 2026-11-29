import json
from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END
from ollama import Client

from .config import settings
from .schemas import ResearchQuery
from .trial_search import search_trials


class AgentState(TypedDict, total=False):
    question: str
    parsed_query: dict[str, Any]
    trials: list[dict[str, Any]]
    total_count: int
    message: str
    error: str


ollama_client = Client(host=settings.ollama_host)


def interpret_question(state: AgentState) -> AgentState:
    system_prompt = (
        "You are the query-understanding component of a clinical-trial search application. "
        "Convert the user's request into the supplied JSON schema. "
        "Extract a disease/condition and an intervention only when supported by the question. "
        "Set recruiting_only=true only if the user asks for recruiting/currently recruiting trials. "
        "Do not infer patient eligibility. If no disease or health condition can be identified, "
        "set condition=null, clarification_needed=true, and ask a concise clarification question. "
        "Do not answer the medical question and do not invent facts."
    )
    response = ollama_client.chat(
        model=settings.ollama_model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": state["question"]},
        ],
        format=ResearchQuery.model_json_schema(),
        options={"temperature": 0},
    )
    content = response.message.content
    parsed = ResearchQuery.model_validate(json.loads(content))
    return {"parsed_query": parsed.model_dump()}


def route_after_interpret(state: AgentState) -> str:
    parsed = ResearchQuery.model_validate(state["parsed_query"])
    return "clarify" if parsed.clarification_needed or not parsed.condition else "search"


def clarify(state: AgentState) -> AgentState:
    parsed = ResearchQuery.model_validate(state["parsed_query"])
    return {
        "trials": [],
        "total_count": 0,
        "message": parsed.clarification_question or "Which disease or health condition should I search for?",
    }


def run_trial_search(state: AgentState) -> AgentState:
    parsed = ResearchQuery.model_validate(state["parsed_query"])
    total_count, trials = search_trials(parsed)
    return {
        "trials": [trial.model_dump() for trial in trials],
        "total_count": total_count,
        "message": (
            f"Found {total_count} matching registry records. Showing {len(trials)}."
            if total_count else "No matching trials were returned. Try a broader disease or intervention term."
        ),
    }


def build_agent():
    graph = StateGraph(AgentState)
    graph.add_node("interpret", interpret_question)
    graph.add_node("clarify", clarify)
    graph.add_node("search", run_trial_search)

    graph.add_edge(START, "interpret")
    graph.add_conditional_edges(
        "interpret",
        route_after_interpret,
        {"clarify": "clarify", "search": "search"},
    )
    graph.add_edge("clarify", END)
    graph.add_edge("search", END)
    return graph.compile()


agent = build_agent()


def run_research(question: str) -> dict:
    result = agent.invoke({"question": question})
    parsed = ResearchQuery.model_validate(result["parsed_query"])
    return {
        "question": question,
        "parsed_query": parsed,
        "total_count": result.get("total_count", 0),
        "trials": result.get("trials", []),
        "message": result.get("message", ""),
        "model": settings.ollama_model,
    }

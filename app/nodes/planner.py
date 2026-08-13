from app.state import GraphState
from app.schemas import PlannerOutput
from app.prompts import PLANNER_SYSTEM_PROMPT
from app.llm import llm


def planner_node(state: GraphState) -> GraphState:
    """
    Planner Agent

    Reads the user's question and generates a structured research plan.
    """

    question = state["question"]

    planner_output: PlannerOutput = llm.invoke(
        system_prompt=PLANNER_SYSTEM_PROMPT,
        user_prompt=question,
        output_schema=PlannerOutput,
    )

    state["planner_output"] = planner_output

    return state
from app.state import GraphState

from app.nodes.planner import planner_node
from app.nodes.researcher import researcher_node
from app.nodes.summarizer import summarizer_node
from app.nodes.reviewer import reviewer_node


state: GraphState = {
    "question": "Compare GPT-4, Claude and Gemini for enterprise document analysis.",

    "planner_output": None,

    "research_output": None,

    "summary_output": None,

    "review_output": None,

    "final_answer": None,
}

state = planner_node(state)
state = researcher_node(state)
state = summarizer_node(state)
state = reviewer_node(state)

print()

print(state["review_output"])

print()

print(state["review_output"].model_dump())
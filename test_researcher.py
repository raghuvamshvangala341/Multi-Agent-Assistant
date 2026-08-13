from app.nodes.planner import planner_node
from app.nodes.researcher import researcher_node

from app.state import GraphState


state: GraphState = {

    "question": "Compare GPT-4, Claude and Gemini for enterprise document analysis.",

    "planner_output": None,

    "research_output": None,

    "summary_output": None,

    "review_output": None,

    "final_answer": None,

}

state = planner_node(state)
print("=" * 100)
print("PLANNER OUTPUT")
print("=" * 100)

print(state["planner_output"])

print()

print(state["planner_output"].model_dump())

state = researcher_node(state)

print()

print(state["research_output"])

print()

print(state["research_output"].model_dump())
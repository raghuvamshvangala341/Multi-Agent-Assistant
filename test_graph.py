from app.graph import graph

initial_state = {

    "question": "Compare GPT-4, Claude and Gemini for enterprise document analysis.",

    "planner_output": None,

    "research_output": None,

    "summary_output": None,

    "review_output": None,

    "final_answer": None,

}

result = graph.invoke(initial_state)

print()

print("=" * 80)
print("Planner")
print("=" * 80)

print(result["planner_output"])

print()

print("=" * 80)
print("Research")
print("=" * 80)

print(result["research_output"])

print()

print("=" * 80)
print("Summary")
print("=" * 80)

print(result["summary_output"])

print()

print("=" * 80)
print("Review")
print("=" * 80)

print(result["review_output"])
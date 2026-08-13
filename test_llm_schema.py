from app.llm import llm
from app.schemas import PlannerOutput

result = llm.invoke(
    system_prompt="""
You are a planning agent.
Return only the requested structured output.
""",
    user_prompt="""
Compare GPT-4, Claude and Gemini.
""",
    output_schema=PlannerOutput,
)

print(result)
print(result.model_dump())
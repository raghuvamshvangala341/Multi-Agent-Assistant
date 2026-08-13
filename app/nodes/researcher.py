from app.state import GraphState
from app.schemas import (
    ResearchOutput,
    SearchResult,
)

from app.prompts import RESEARCHER_SYSTEM_PROMPT
from app.services.search import search_service
from app.llm import llm


def researcher_node(state: GraphState) -> GraphState:
    """
    Research Agent

    Executes planner research queries using Tavily
    and converts search results into ResearchOutput.
    """

    planner_output = state["planner_output"]

    all_search_results: list[SearchResult] = []

    for query in planner_output.research_queries:

        results = search_service.search(
            query=query,
            max_results=3,
        )

        all_search_results.extend(results)

    research_context = ""

    for index, result in enumerate(all_search_results, start=1):

        research_context += f"""
Result {index}

Title:
{result.title}

URL:
{result.url}

Content:
{result.content}

Score:
{result.score}

----------------------------------------
"""

    user_prompt = f"""
User Objective

{planner_output.objective}

Research Tasks

{planner_output.subtasks}

Collected Search Results

{research_context}
"""

    research_output = llm.invoke(
        system_prompt=RESEARCHER_SYSTEM_PROMPT,
        user_prompt=user_prompt,
        output_schema=ResearchOutput,
    )

    state["research_output"] = research_output

    return state
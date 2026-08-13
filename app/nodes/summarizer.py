from app.state import GraphState
from app.schemas import SummaryOutput

from app.prompts import SUMMARIZER_SYSTEM_PROMPT
from app.llm import llm


def summarizer_node(state: GraphState) -> GraphState:
    """
    Summarizer Agent

    Converts structured research into a readable report.
    """

    planner = state["planner_output"]
    research = state["research_output"]

    findings_text = ""

    for finding in research.findings:

        findings_text += f"""
Topic:
{finding.topic}

Content:
{finding.content}

Source:
{finding.source}

----------------------------------------
"""

    user_prompt = f"""
User Objective

{planner.objective}

Expected Output

{planner.expected_output}

Research Findings

{findings_text}

Overall Confidence

{research.confidence_score}
"""

    summary_output = llm.invoke(
        system_prompt=SUMMARIZER_SYSTEM_PROMPT,
        user_prompt=user_prompt,
        output_schema=SummaryOutput,
    )

    state["summary_output"] = summary_output

    return state
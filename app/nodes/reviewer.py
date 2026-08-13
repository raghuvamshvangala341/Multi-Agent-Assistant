from app.state import GraphState
from app.schemas import ReviewOutput
from app.prompts import REVIEWER_SYSTEM_PROMPT
from app.llm import llm


def reviewer_node(state: GraphState) -> GraphState:
    """
    Reviewer Agent

    Reviews the planner, research and summary outputs,
    then generates a quality assessment.
    """

    planner = state["planner_output"]
    research = state["research_output"]
    summary = state["summary_output"]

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
Planner Objective

{planner.objective}

Planner Subtasks

{planner.subtasks}

Expected Output

{planner.expected_output}

Research Findings

{findings_text}

Research Confidence

{research.confidence_score}

Executive Summary

{summary.executive_summary}

Comparison Table

{summary.comparison_table}

Key Points

{summary.key_points}

Recommendation

{summary.recommendation}
"""

    review_output = llm.invoke(
        system_prompt=REVIEWER_SYSTEM_PROMPT,
        user_prompt=user_prompt,
        output_schema=ReviewOutput,
    )

    state["review_output"] = review_output

    return state
from typing import Optional

from typing_extensions import TypedDict

from app.schemas import (
    PlannerOutput,
    ResearchOutput,
    SummaryOutput,
    ReviewOutput
)


class GraphState(TypedDict):

    question: str

    planner_output: Optional[PlannerOutput]

    research_output: Optional[ResearchOutput]

    summary_output: Optional[SummaryOutput]

    review_output: Optional[ReviewOutput]

    final_answer: Optional[str]
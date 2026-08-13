from typing import List, Dict, Any, Literal

from pydantic import BaseModel, Field


# ---------------------------------------------------
# Planner Output
# ---------------------------------------------------

class PlannerOutput(BaseModel):

    objective: str = Field(
        ...,
        description="Overall objective."
    )

    subtasks: List[str] = Field(
        default_factory=list,
        description="Research subtasks."
    )

    research_queries: List[str] = Field(
        default_factory=list,
        description="Queries for researcher."
    )

    expected_output: List[str] = Field(
        default_factory=list,
        description="Expected deliverables."
    )


# ---------------------------------------------------
# Research Finding
# ---------------------------------------------------

class ResearchFinding(BaseModel):

    topic: str

    content: str

    source: str


# ---------------------------------------------------
# Research Output
# ---------------------------------------------------

class ResearchOutput(BaseModel):

    findings: List[ResearchFinding] = Field(
        default_factory=list
    )

    citations: List[str] = Field(
        default_factory=list
    )

    retrieved_documents: List[str] = Field(
        default_factory=list
    )

    confidence_score: float = Field(
        default=0.0,
        ge=0,
        le=1
    )

    execution_metadata: Dict[str, Any] = Field(
        default_factory=dict
    )


# ---------------------------------------------------
# Summary Output
# ---------------------------------------------------

class SummaryOutput(BaseModel):

    executive_summary: str

    comparison_table: str

    key_points: List[str]

    recommendation: str


# ---------------------------------------------------
# Review Output
# ---------------------------------------------------

class ReviewOutput(BaseModel):

    status: Literal["PASS", "FAIL"]

    quality_score: int = Field(
        ge=0,
        le=100
    )

    detected_issues: List[str]

    missing_information: List[str]

    revision_requests: List[str]

# ---------------------------------------------------
# Search Result
# ---------------------------------------------------

# ---------------------------------------------------
# Search Result
# ---------------------------------------------------

class SearchResult(BaseModel):

    title: str

    url: str

    content: str

    score: float

class ResearchFinding(BaseModel):

    topic: str

    content: str

    source: str
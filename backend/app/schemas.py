from pydantic import BaseModel, Field, ConfigDict


class ResearchRequest(BaseModel):
    question: str = Field(min_length=8, max_length=1000)


class ResearchQuery(BaseModel):
    condition: str | None = Field(
        default=None,
        description="Disease or health condition being researched. Null if not identifiable."
    )
    intervention: str | None = Field(
        default=None,
        description="Drug, treatment, procedure or intervention explicitly requested, otherwise null."
    )
    recruiting_only: bool = Field(
        default=False,
        description="True only when the user explicitly asks for recruiting or currently recruiting trials."
    )
    max_results: int = Field(default=10, ge=1, le=20)
    clarification_needed: bool = False
    clarification_question: str | None = None


class TrialResult(BaseModel):
    nct_id: str
    brief_title: str
    overall_status: str | None = None
    phases: list[str] = Field(default_factory=list)
    study_type: str | None = None
    conditions: list[str] = Field(default_factory=list)
    interventions: list[str] = Field(default_factory=list)
    brief_summary: str | None = None
    eligibility_criteria: str | None = None
    minimum_age: str | None = None
    maximum_age: str | None = None
    sex: str | None = None
    url: str


class ResearchResponse(BaseModel):
    question: str
    parsed_query: ResearchQuery
    total_count: int
    trials: list[TrialResult] = Field(default_factory=list)
    message: str
    model: str

from pydantic import BaseModel, Field
from typing import List


class ScenarioRequest(BaseModel):
    description: str = Field(
        ...,
        min_length=10,
        description="Opis scenarija za koji se bira tehnologija kontejnerizacije."
    )


class TechnologyScore(BaseModel):
    technology: str
    score: int
    reasons: List[str]


class ScenarioResponse(BaseModel):
    recommended_technology: str
    explanation: str
    scores: List[TechnologyScore]
    security_notes: List[str]
    operational_notes: List[str]
    ai_context_example: str
from typing import Literal
from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    project_request: str = Field(min_length=10)


class Requirement(BaseModel):
    item: str
    status: Literal["confirmed", "unclear", "missing"]
    evidence: str | None = None
    reason: str


class AnalyzeResponse(BaseModel):
    original_request: str
    requirements: list[Requirement]
    detected_features: list[str]
    vague_words: list[str]
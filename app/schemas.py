from typing import Literal

from pydantic import BaseModel, Field


class PolicyQuestion(BaseModel):
    question: str = Field(..., min_length=5, max_length=500)
    plan_type: Literal["medicare", "medicaid", "commercial"]
    state_code: str | None = Field(default=None, min_length=2, max_length=2)


class Citation(BaseModel):
    document_name: str
    page_number: int = Field(..., ge=1)
    snippet: str


class PolicyAnswer(BaseModel):
    answer: str
    citations: list[Citation]
    confidence: float = Field(..., ge=0, le=1)

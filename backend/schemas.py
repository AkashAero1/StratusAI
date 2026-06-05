from pydantic import BaseModel


class ConsultRequest(BaseModel):
    problem: str
    industry: str
    company_size: str
    goal: str


class ConsultResponse(BaseModel):
    report: str
    current_stage: str
    error: str | None = None

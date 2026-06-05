from typing import TypedDict, List, Optional


class ConsultantState(TypedDict):

    problem: str
    industry: str
    company_size: str
    goal: str

    research_findings: Optional[str]
    frameworks_applied: Optional[str]
    strategic_options: Optional[List[str]]
    critiques: Optional[str]
    final_recommendation: Optional[str]
    report: Optional[str]

    current_stage: Optional[str]
    error: Optional[str]

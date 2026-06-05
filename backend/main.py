from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.schemas import ConsultRequest, ConsultResponse
from backend.graph.graph import consultant_graph

app = FastAPI(
    title="Agentic Consultant API",
    description="Multi-agent business consulting",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def root():
    return {"status": "Agentic Consultant API is running"}


@app.post("/consult", response_model=ConsultResponse)
def consult(request: ConsultRequest):
    try:
        initial_state = {
            "problem": request.problem,
            "industry": request.industry,
            "company_size": request.company_size,
            "goal": request.goal,
            "research_findings": None,
            "frameworks_applied": None,
            "strategic_options": None,
            "critiques": None,
            "final_recommendation": None,
            "report": None,
            "current_stage": "starting",
            "error": None
        }

        final_state = consultant_graph.invoke(initial_state)

        return ConsultResponse(
            report=final_state["report"],
            current_stage=final_state["current_stage"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
def health():
    return {"status": "healthy"}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.core.schemas import OperationRequest, OperationResponse
from app.core.orchestrator import CommerceAgentOrchestrator

app = FastAPI(
    title="Cross-Border Commerce Agent OS",
    description="A multi-agent operating system for cross-border e-commerce growth, risk, listings, and supply orchestration.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

orchestrator = CommerceAgentOrchestrator()


@app.get("/")
def dashboard() -> FileResponse:
    return FileResponse("app/static/index.html")


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "crossborder-agent-system"}


@app.get("/api/agents")
def agents() -> list[dict[str, str]]:
    return orchestrator.agent_catalog()


@app.post("/api/operate", response_model=OperationResponse)
def operate(request: OperationRequest) -> OperationResponse:
    return orchestrator.run(request)

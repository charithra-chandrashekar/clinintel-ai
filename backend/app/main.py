from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from ollama import Client
from ollama import ResponseError

from .agent import run_research
from .config import settings
from .schemas import ResearchRequest, ResearchResponse

app = FastAPI(
    title="ClinIntel AI",
    version="0.1.0",
    description="Local-first oncology clinical-trial discovery research prototype.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    try:
        models = Client(host=settings.ollama_host).list()
        available = [
            item.model for item in models.models
        ]
        model_ready = any(
            name == settings.ollama_model or name.startswith(settings.ollama_model + ":")
            for name in available
        )
        return {
            "status": "ok" if model_ready else "model_not_found",
            "ollama_host": settings.ollama_host,
            "configured_model": settings.ollama_model,
            "available_models": available,
        }
    except Exception as exc:
        return {
            "status": "ollama_unavailable",
            "detail": str(exc),
            "ollama_host": settings.ollama_host,
        }


@app.post("/api/research", response_model=ResearchResponse)
def research(request: ResearchRequest):
    try:
        result = run_research(request.question)
        return ResearchResponse(**result)
    except (ConnectionError, ResponseError) as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Local LLM unavailable. Check that Ollama is running and {settings.ollama_model} is installed. Details: {exc}",
        ) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Research workflow failed: {exc}") from exc

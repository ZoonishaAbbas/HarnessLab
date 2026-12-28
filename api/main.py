
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from harness.evaluator import evaluate_runs
from agent.interface import run_agent

app = FastAPI(title="HarnessLab API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class TaskRequest(BaseModel):
    task: str


@app.get("/")
def home():
    return {"message": "HarnessLab API is running"}


@app.post("/run")
def execute_agent(request: TaskRequest):
    try:
        if not request.task.strip():
            raise HTTPException(
                status_code=400,
                detail="Task cannot be empty."
            )

        result = run_agent(request.task)

        return {
            "status": "success",
            "result": result
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

@app.get("/metrics")
def get_metrics():
    try:
        return evaluate_runs()
    except FileNotFoundError:
        return {
            "total_executions": 0,
            "successful_executions": 0,
            "failed_verifications": 0,
            "retries": 0,
            "success_rate": 0
        }
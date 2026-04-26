from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from backend.common.models import ActionType
from backend.control_plane.service import ControlPlaneService

app = FastAPI(title="Legion Control Plane", version="0.1.0")
service = ControlPlaneService()


class SubmitActionRequest(BaseModel):
    agent_id: str
    goal_id: str
    action_type: ActionType
    summary: str
    payload: dict = Field(default_factory=dict)


class ApprovalRequest(BaseModel):
    action_id: str
    approved_by: str
    approved: bool
    rationale: str


class SubmitTaskRequest(BaseModel):
    user_id: str
    goal_id: str
    prompt: str
    context: dict = Field(default_factory=dict)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "legion-control-plane"}


@app.post("/v1/actions")
def submit_action(body: SubmitActionRequest) -> dict:
    return service.submit_action(
        agent_id=body.agent_id,
        goal_id=body.goal_id,
        action_type=body.action_type,
        summary=body.summary,
        payload=body.payload,
    )


@app.post("/v1/approvals")
def approve_action(body: ApprovalRequest) -> dict:
    return service.approve_action(
        action_id=body.action_id,
        approved_by=body.approved_by,
        approved=body.approved,
        rationale=body.rationale,
    )


@app.post("/v1/tasks")
def submit_task(body: SubmitTaskRequest) -> dict:
    return service.submit_task(
        user_id=body.user_id,
        goal_id=body.goal_id,
        prompt=body.prompt,
        context=body.context,
    )

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ActionType(str, Enum):
    READ = "read"
    WRITE = "write"
    EXECUTE = "execute"
    POST = "post"
    INFRA = "infra"
    ACCOUNT = "account"


class AgentAction(BaseModel):
    action_id: str
    goal_id: str
    agent_id: str
    action_type: ActionType
    summary: str
    payload: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class PolicyDecision(BaseModel):
    action_id: str
    risk_level: RiskLevel
    allowed: bool
    approval_required: bool
    reason: str
    controls: list[str] = Field(default_factory=list)


class ApprovalRecord(BaseModel):
    action_id: str
    approved_by: str
    approved: bool
    rationale: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class AgentRole(str, Enum):
    MASTER_CONTROL = "master_control"
    WORKER = "worker"
    BUILDER = "builder"
    WATCHDOG = "watchdog"


class UserTaskRequest(BaseModel):
    task_id: str
    user_id: str
    goal_id: str
    prompt: str
    context: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class SubTask(BaseModel):
    subtask_id: str
    name: str
    description: str
    role: AgentRole
    requires_module_build: bool = False
    dependencies: list[str] = Field(default_factory=list)


class AgentAssignment(BaseModel):
    agent_id: str
    role: AgentRole
    prompt: str
    subtask_id: str


class TaskExecutionPlan(BaseModel):
    task_id: str
    refined_prompt: str
    subtasks: list[SubTask] = Field(default_factory=list)
    assignments: list[AgentAssignment] = Field(default_factory=list)

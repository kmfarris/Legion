from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

from backend.audit_log.event_log import AppendOnlyEventLog
from backend.common.models import ActionType, AgentAction, ApprovalRecord, UserTaskRequest
from backend.master_control.controller import MasterControl
from backend.sandbox_runtime.executor import SandboxExecutor


@dataclass
class ControlPlaneService:
    master_control: MasterControl = field(default_factory=MasterControl)
    sandbox_executor: SandboxExecutor = field(default_factory=SandboxExecutor)
    event_log: AppendOnlyEventLog = field(default_factory=AppendOnlyEventLog)

    def submit_action(
        self,
        agent_id: str,
        goal_id: str,
        action_type: ActionType,
        summary: str,
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        action = AgentAction(
            action_id=str(uuid4()),
            goal_id=goal_id,
            agent_id=agent_id,
            action_type=action_type,
            summary=summary,
            payload=payload,
        )
        self.event_log.append("proposed_action", action.model_dump())

        decision = self.master_control.review_action(action)
        result: dict[str, Any] = {
            "action": action.model_dump(),
            "decision": decision.model_dump(),
            "execution": None,
        }

        if not decision.allowed:
            return result

        if decision.approval_required:
            return result

        execution = self.sandbox_executor.run(
            module_name=payload.get("module_name", "default_module"),
            args=payload.get("args", {}),
            profile=payload.get("sandbox_profile", "marketing_low"),
        )
        self.event_log.append("execution_result", execution)
        result["execution"] = execution
        return result

    def approve_action(self, action_id: str, approved_by: str, approved: bool, rationale: str) -> dict[str, Any]:
        record = ApprovalRecord(
            action_id=action_id,
            approved_by=approved_by,
            approved=approved,
            rationale=rationale,
        )
        self.master_control.register_approval(record)
        return {"status": "recorded", "approval": record.model_dump()}

    def submit_task(self, user_id: str, goal_id: str, prompt: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        task = UserTaskRequest(
            task_id=str(uuid4()),
            user_id=user_id,
            goal_id=goal_id,
            prompt=prompt,
            context=context or {},
        )
        return self.master_control.intake_user_task(task)

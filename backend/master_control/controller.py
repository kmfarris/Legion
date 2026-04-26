from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from backend.audit_log.event_log import AppendOnlyEventLog
from backend.common.models import AgentAction, ApprovalRecord, PolicyDecision, UserTaskRequest
from backend.master_control.orchestrator import TaskOrchestrator
from backend.policy_engine.engine import PolicyEngine


@dataclass
class MasterControl:
    policy_engine: PolicyEngine = field(default_factory=PolicyEngine)
    event_log: AppendOnlyEventLog = field(default_factory=AppendOnlyEventLog)
    orchestrator: TaskOrchestrator = field(default_factory=TaskOrchestrator)

    def review_action(self, action: AgentAction) -> PolicyDecision:
        decision = self.policy_engine.evaluate(action)
        self.event_log.append(
            "policy_decision",
            {
                "action_id": action.action_id,
                "agent_id": action.agent_id,
                "risk": decision.risk_level,
                "allowed": decision.allowed,
                "approval_required": decision.approval_required,
                "reason": decision.reason,
            },
        )
        return decision

    def register_approval(self, approval: ApprovalRecord) -> None:
        self.event_log.append(
            "approval_recorded",
            {
                "action_id": approval.action_id,
                "approved_by": approval.approved_by,
                "approved": approval.approved,
                "rationale": approval.rationale,
            },
        )

    def quarantine_agent(self, agent_id: str, reason: str) -> dict[str, Any]:
        event = self.event_log.append(
            "agent_quarantined", {"agent_id": agent_id, "reason": reason}
        )
        return {"agent_id": agent_id, "status": "quarantined", "event_hash": event.hash_value}

    def intake_user_task(self, request: UserTaskRequest) -> dict[str, Any]:
        plan = self.orchestrator.create_plan(request)
        self.event_log.append(
            "task_received",
            {
                "task_id": request.task_id,
                "goal_id": request.goal_id,
                "user_id": request.user_id,
            },
        )
        self.event_log.append(
            "task_refined",
            {
                "task_id": request.task_id,
                "refined_prompt": plan.refined_prompt,
                "subtask_count": len(plan.subtasks),
            },
        )
        self.event_log.append(
            "agent_assignments_created",
            {
                "task_id": request.task_id,
                "assignments": [assignment.model_dump() for assignment in plan.assignments],
            },
        )
        return plan.model_dump()

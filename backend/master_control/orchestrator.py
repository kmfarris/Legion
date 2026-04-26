from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

from backend.common.models import (
    AgentAssignment,
    AgentRole,
    SubTask,
    TaskExecutionPlan,
    UserTaskRequest,
)


@dataclass
class TaskOrchestrator:
    """Master Control task decomposition and assignment logic."""

    def refine_prompt(self, request: UserTaskRequest) -> str:
        return (
            "You are a Legion execution agent. Follow user-approved goal only. "
            "Use native tool calling intentionally. Log every action with rationale. "
            "Stop and request approval for side effects. "
            f"User goal: {request.prompt}"
        )

    def create_plan(self, request: UserTaskRequest) -> TaskExecutionPlan:
        refined_prompt = self.refine_prompt(request)
        subtasks = self._decompose_task(request.prompt)
        assignments: list[AgentAssignment] = []

        for subtask in subtasks:
            agent_id = f"agent-{uuid4()}"
            assignments.append(
                AgentAssignment(
                    agent_id=agent_id,
                    role=subtask.role,
                    prompt=f"{refined_prompt}\nSubtask: {subtask.description}",
                    subtask_id=subtask.subtask_id,
                )
            )

            if subtask.requires_module_build:
                builder_id = f"agent-{uuid4()}"
                assignments.append(
                    AgentAssignment(
                        agent_id=builder_id,
                        role=AgentRole.BUILDER,
                        prompt=(
                            "Create or update Ansible module needed by worker. "
                            "Keep module least-privilege, testable, and sandbox-safe. "
                            f"Target subtask: {subtask.description}"
                        ),
                        subtask_id=subtask.subtask_id,
                    )
                )

        return TaskExecutionPlan(
            task_id=request.task_id,
            refined_prompt=refined_prompt,
            subtasks=subtasks,
            assignments=assignments,
        )

    def _decompose_task(self, prompt: str) -> list[SubTask]:
        normalized = prompt.lower()
        subtasks: list[SubTask] = []

        if any(token in normalized for token in ["social", "post", "x", "linkedin", "twitter"]):
            subtasks.append(
                SubTask(
                    subtask_id=f"subtask-{uuid4()}",
                    name="content_strategy",
                    description="Generate compliant social content candidates and schedule plan.",
                    role=AgentRole.WORKER,
                    requires_module_build=True,
                )
            )
        if any(token in normalized for token in ["infra", "ansible", "deploy", "server"]):
            subtasks.append(
                SubTask(
                    subtask_id=f"subtask-{uuid4()}",
                    name="infrastructure_automation",
                    description="Prepare Ansible playbook and run sandbox simulation for infrastructure changes.",
                    role=AgentRole.WORKER,
                    requires_module_build=True,
                )
            )
        if any(token in normalized for token in ["support", "email", "inbox", "customer"]):
            subtasks.append(
                SubTask(
                    subtask_id=f"subtask-{uuid4()}",
                    name="support_triage",
                    description="Classify support messages and draft responses under policy constraints.",
                    role=AgentRole.WORKER,
                    requires_module_build=False,
                )
            )

        if not subtasks:
            subtasks.append(
                SubTask(
                    subtask_id=f"subtask-{uuid4()}",
                    name="general_execution",
                    description="Execute the user-approved goal through smallest safe sequence of actions.",
                    role=AgentRole.WORKER,
                    requires_module_build=False,
                )
            )

        return subtasks

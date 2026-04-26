# Master Control Spec (V1)

## Responsibilities
- Mandatory policy decision point for all non-read actions.
- Intake all user prompts before worker execution.
- Refine user prompts into agent-operational instructions.
- Decompose complex goals into subtasks and delegate to worker agents.
- Spawn builder agents for module/playbook creation when required.
- Route actions to auto-approve, approval queue, or block.
- Trigger interventions: pause, quarantine, terminate.
- Assign peer-monitoring tasks to watchdog agents.

## API Primitives
- `intake_user_task(UserTaskRequest)` -> `TaskExecutionPlan`
- `review_action(action)` -> `PolicyDecision`
- `register_approval(ApprovalRecord)`
- `quarantine_agent(agent_id, reason)`

## Intervention Rules
- Missing goal binding: immediate block.
- Policy mismatch or anomaly spike: quarantine + alert.
- Repeated near-miss actions: elevate risk tier for agent.

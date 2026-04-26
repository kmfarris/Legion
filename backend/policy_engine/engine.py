from __future__ import annotations

from dataclasses import dataclass

from backend.common.models import ActionType, AgentAction, PolicyDecision, RiskLevel


HIGH_RISK_TYPES = {ActionType.POST, ActionType.INFRA, ActionType.ACCOUNT}


@dataclass
class PolicyEngine:
    """Risk-based decision engine for Master Control routing."""

    def evaluate(self, action: AgentAction) -> PolicyDecision:
        if not action.goal_id:
            return PolicyDecision(
                action_id=action.action_id,
                risk_level=RiskLevel.CRITICAL,
                allowed=False,
                approval_required=True,
                reason="Goal binding is required for all actions.",
                controls=["reject_missing_goal"],
            )

        if action.action_type in HIGH_RISK_TYPES:
            return PolicyDecision(
                action_id=action.action_id,
                risk_level=RiskLevel.HIGH,
                allowed=True,
                approval_required=True,
                reason="High-risk action requires human approval.",
                controls=["human_approval", "enhanced_audit"],
            )

        if action.action_type == ActionType.EXECUTE:
            return PolicyDecision(
                action_id=action.action_id,
                risk_level=RiskLevel.MEDIUM,
                allowed=True,
                approval_required=True,
                reason="Execution actions require Master Control checkpoint.",
                controls=["master_control_checkpoint"],
            )

        return PolicyDecision(
            action_id=action.action_id,
            risk_level=RiskLevel.LOW,
            allowed=True,
            approval_required=False,
            reason="Low-risk action allowed under policy.",
            controls=["standard_audit"],
        )

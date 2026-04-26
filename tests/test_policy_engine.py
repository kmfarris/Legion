from backend.common.models import ActionType, AgentAction
from backend.policy_engine.engine import PolicyEngine


def test_high_risk_actions_require_approval() -> None:
    engine = PolicyEngine()
    action = AgentAction(
        action_id="1",
        goal_id="goal-1",
        agent_id="agent-1",
        action_type=ActionType.POST,
        summary="Post to social",
        payload={},
    )
    decision = engine.evaluate(action)
    assert decision.approval_required is True
    assert decision.allowed is True

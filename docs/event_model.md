# Legion Event Model (V1)

Core events:
- `proposed_action`
- `policy_decision`
- `approval_request`
- `approval_recorded`
- `execution_result`
- `agent_quarantined`

Event requirements:
- Immutable append-only writes.
- Hash-chained tamper evidence (`prev_hash` and `hash`).
- Actor, goal, policy, and artifact references in payload.
- Reconstructable timeline per `agent_id`, `goal_id`, and `action_id`.

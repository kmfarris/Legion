# Marketing Ops Workflows (V1)

## Workflow A: Campaign Drafting
1. User creates campaign goal and constraints.
2. Agent generates post variants and rationale.
3. Policy engine checks voice and forbidden-topic rules.
4. Master Control queues for review or scheduling.

## Workflow B: Scheduled Posting
1. Approved draft enters scheduler.
2. Posting agent executes in `marketing_low` sandbox.
3. Result and platform response logged to audit trail.

## Workflow C: Competitive Engagement (Shade-with-Guardrails)
1. Agent drafts response with tone cap.
2. Guardrail policy enforces no harassment/defamation patterns.
3. Medium/high risk responses require human approval.

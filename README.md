# Legion

Security-first multi-agent orchestration platform with a Python control plane, local Ollama integration, and a Vue command cockpit.

## V1 Focus
- Governance core with Master Control oversight.
- Risk-based approvals for side-effecting actions.
- Internet-enabled, host-isolated sandbox execution.
- Full audit log with tamper-evident chaining.
- Marketing ops workflows with policy guardrails.

## Quick start
1. Create Python 3.12 virtualenv.
2. Install backend dependencies: `pip install -r backend/requirements.txt`.
3. Start API: `uvicorn backend.control_plane.api:app --reload --port 8080`.
4. Start frontend: `cd frontend/vue-cockpit && npm install && npm run dev`.

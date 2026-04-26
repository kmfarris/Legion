# Legion Threat Model (V1)

## Assets
- User goals and constraints.
- Credentials and API tokens.
- Agent-generated scripts and modules.
- Action/event audit trails.

## Adversaries
- Prompt-injected external content.
- Malicious or compromised agent modules.
- Insider misuse via over-privileged policies.
- Supply chain compromise of container images/modules.

## Top Threats and Mitigations
1. Goal drift / unauthorized action.
   - Enforce goal-binding on every action.
   - Master Control policy check before execution.
2. Host compromise from sandbox breakout.
   - No host mounts, minimal capabilities, seccomp, read-only rootfs.
3. Data exfiltration.
   - Domain allowlists, per-task ephemeral credentials, response redaction.
4. Tampered audit trails.
   - Hash-chained append-only events and periodic integrity verification.
5. Agent collusion.
   - Randomized cross-agent watchdog assignments and anomaly scoring.

## Risk Taxonomy
- low: read-only analysis, internal drafting.
- medium: execution without external side effects.
- high: external posting, infra/account changes.
- critical: policy bypass attempts, missing goal binding, credential abuse.

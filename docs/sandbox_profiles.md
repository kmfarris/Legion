# Sandbox Runtime Profiles (V1)

## Baseline Isolation
- Runtime: containerized ephemeral workers.
- Root filesystem read-only.
- Writable space in bounded tmpfs.
- No host filesystem mounts.
- Unprivileged user namespace.

## Network Tiers
- `restricted`: no internet, internal-only endpoints.
- `marketing_low`: internet allowed with domain allowlist.
- `infra_review`: broader infra domains + tighter approval gates.

## Credential Isolation
- Task-scoped short-lived tokens.
- No long-lived credentials in module code.
- Secret injection at runtime with automatic revocation.

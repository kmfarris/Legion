from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class SandboxProfile:
    name: str
    allow_internet: bool
    cpu_limit: float
    memory_mb: int
    writable_tmpfs_mb: int
    allowed_domains: list[str]


DEFAULT_PROFILES = {
    "marketing_low": SandboxProfile(
        name="marketing_low",
        allow_internet=True,
        cpu_limit=1.0,
        memory_mb=1024,
        writable_tmpfs_mb=256,
        allowed_domains=["api.x.com", "api.linkedin.com", "api.meta.com"],
    ),
    "infra_review": SandboxProfile(
        name="infra_review",
        allow_internet=True,
        cpu_limit=2.0,
        memory_mb=2048,
        writable_tmpfs_mb=512,
        allowed_domains=["github.com", "registry.terraform.io"],
    ),
}


class SandboxExecutor:
    """Execution adapter for containerized, host-isolated tasks."""

    def run(self, module_name: str, args: dict[str, Any], profile: str = "marketing_low") -> dict[str, Any]:
        sandbox = DEFAULT_PROFILES.get(profile)
        if sandbox is None:
            raise ValueError(f"Unknown sandbox profile: {profile}")

        # Placeholder for container runtime call (containerd/firecracker/nomad).
        # This must run with zero host mounts and scoped ephemeral credentials.
        return {
            "module": module_name,
            "profile": sandbox.name,
            "status": "simulated_success",
            "stdout": "Execution completed in sandbox",
            "metadata": {
                "internet_enabled": sandbox.allow_internet,
                "cpu_limit": sandbox.cpu_limit,
                "memory_mb": sandbox.memory_mb,
            },
            "args": args,
        }

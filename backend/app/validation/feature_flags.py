"""Feature Flags — Toggle features for A/B testing and gradual rollouts."""
from dataclasses import dataclass, field
from typing import Any
import hashlib


@dataclass
class Flag:
    name: str
    enabled: bool
    rollout_percentage: float = 100.0
    variants: dict[str, Any] = field(default_factory=dict)


class FeatureFlags:
    def __init__(self):
        self._flags: dict[str, Flag] = {}

    def register_flag(self, name: str, enabled: bool = False, rollout_percentage: float = 100.0, variants: dict | None = None):
        self._flags[name] = Flag(name=name, enabled=enabled, rollout_percentage=rollout_percentage, variants=variants or {})

    def is_enabled(self, flag_name: str, user_id: str | None = None) -> bool:
        flag = self._flags.get(flag_name)
        if not flag or not flag.enabled:
            return False
        if user_id and flag.rollout_percentage < 100:
            hash_val = int(hashlib.md5(f"{flag_name}:{user_id}".encode()).hexdigest(), 16) % 100
            return hash_val < flag.rollout_percentage
        return True

    def get_variant(self, flag_name: str, user_id: str) -> str | None:
        flag = self._flags.get(flag_name)
        if not flag or not flag.enabled or not flag.variants:
            return None
        hash_val = int(hashlib.md5(f"{flag_name}:{user_id}".encode()).hexdigest(), 16) % 100
        cumulative = 0
        for variant_name, weight in flag.variants.items():
            cumulative += weight
            if hash_val < cumulative:
                return variant_name
        return list(flag.variants.keys())[-1] if flag.variants else None

    def list_flags(self) -> list[dict]:
        return [{"name": f.name, "enabled": f.enabled, "rollout": f.rollout_percentage} for f in self._flags.values()]


feature_flags = FeatureFlags()

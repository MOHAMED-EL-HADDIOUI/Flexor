"""Contextual Bandit — Exploration vs exploitation for recommendations."""
import random
import math
from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class Arm:
    id: str
    pulls: int = 0
    rewards: float = 0.0
    last_pulled: datetime | None = None


class ContextualBandit:
    def __init__(self, exploration_rate: float = 0.1):
        self.exploration_rate = exploration_rate
        self._arms: dict[str, Arm] = {}

    def get_arm(self, arm_id: str) -> Arm:
        if arm_id not in self._arms:
            self._arms[arm_id] = Arm(id=arm_id)
        return self._arms[arm_id]

    def select_arm(self, context: dict) -> str:
        if random.random() < self.exploration_rate:
            return self._explore()
        return self._exploit()

    def update(self, arm_id: str, reward: float):
        arm = self.get_arm(arm_id)
        arm.pulls += 1
        arm.rewards += reward
        arm.last_pulled = datetime.now(timezone.utc)

    def get_value(self, arm_id: str) -> float:
        arm = self.get_arm(arm_id)
        if arm.pulls == 0:
            return 0.0
        return arm.rewards / arm.pulls

    def get_ucb(self, arm_id: str, total_pulls: int) -> float:
        arm = self.get_arm(arm_id)
        if arm.pulls == 0:
            return float('inf')
        avg_reward = arm.rewards / arm.pulls
        exploration_bonus = math.sqrt(2 * math.log(max(total_pulls, 1)) / arm.pulls)
        return avg_reward + exploration_bonus

    def _explore(self) -> str:
        unpulled = [a for a in self._arms.values() if a.pulls == 0]
        if unpulled:
            return random.choice(unpulled).id
        return random.choice(list(self._arms.keys())) if self._arms else ""

    def _exploit(self) -> str:
        if not self._arms:
            return ""
        total_pulls = sum(a.pulls for a in self._arms.values())
        best_arm = max(self._arms.values(), key=lambda a: self.get_ucb(a.id, total_pulls))
        return best_arm.id

    def get_stats(self) -> dict:
        return {
            "total_arms": len(self._arms),
            "total_pulls": sum(a.pulls for a in self._arms.values()),
            "arms": {a.id: {"pulls": a.pulls, "avg_reward": round(self.get_value(a.id), 4)} for a in self._arms.values()},
        }

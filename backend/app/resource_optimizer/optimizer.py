"""Resource Optimizer — Compute, GPU, memory, cost optimization."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class ResourceOptimizer:
    def __init__(self):
        self._resources: dict[str, dict] = {}
        self._optimizations: list[dict] = []

    async def optimize_compute(self, current: dict) -> dict:
        cpu_usage = current.get("cpu_usage", 50)
        if cpu_usage < 30:
            recommendation = "Scale down - low utilization"
            savings = current.get("cpu_capacity", 100) * 0.3 * 0.1
        elif cpu_usage > 80:
            recommendation = "Scale up - high utilization"
            savings = 0
        else:
            recommendation = "Optimal utilization"
            savings = 0

        return {"current_usage": cpu_usage, "recommendation": recommendation, "potential_savings": round(savings, 2)}

    async def optimize_gpu(self, gpu_data: dict) -> dict:
        gpu_usage = gpu_data.get("usage", 50)
        if gpu_usage < 40:
            return {"recommendation": "Reduce GPU allocation", "potential_savings": gpu_data.get("cost", 0) * 0.3}
        return {"recommendation": "GPU utilization optimal", "potential_savings": 0}

    async def optimize_memory(self, memory_data: dict) -> dict:
        used = memory_data.get("used_gb", 0)
        total = memory_data.get("total_gb", 16)
        utilization = used / max(total, 1)
        if utilization < 0.3:
            return {"recommendation": "Reduce memory allocation", "utilization": round(utilization * 100, 1)}
        return {"recommendation": "Memory utilization optimal", "utilization": round(utilization * 100, 1)}

    async def forecast_capacity(self, historical_data: list[dict]) -> dict:
        if len(historical_data) < 5:
            return {"forecast": "insufficient_data"}
        avg_usage = sum(d.get("usage", 50) for d in historical_data) / len(historical_data)
        trend = (historical_data[-1].get("usage", 50) - historical_data[0].get("usage", 50)) / max(len(historical_data), 1)
        return {"current_avg": round(avg_usage, 1), "trend": round(trend, 2), "forecast_30d": round(avg_usage + trend * 30, 1)}

    def get_optimization_history(self) -> list[dict]:
        return self._optimizations[-20:]

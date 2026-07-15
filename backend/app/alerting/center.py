"""Alert Center — KPI alerts, anomaly detection, budget alerts, SLA alerts."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Alert:
    id: str
    alert_type: str
    severity: str  # info, warning, critical
    message: str
    metric: str
    value: float
    threshold: float
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AlertCenter:
    def __init__(self):
        self._alerts: list[Alert] = []
        self._rules: list[dict] = []
        self._counter = 0

    async def check_kpi(self, kpi_name: str, current_value: float, target: float, threshold: float = 0.1) -> dict:
        deviation = abs(current_value - target) / max(target, 1)
        if deviation > threshold:
            self._counter += 1
            alert = Alert(
                id=f"alert_{self._counter}",
                alert_type="kpi",
                severity="warning" if deviation < 0.3 else "critical",
                message=f"{kpi_name} is {current_value:.1f} (target: {target:.1f})",
                metric=kpi_name,
                value=current_value,
                threshold=target,
            )
            self._alerts.append(alert)
            return {"alert": True, "severity": alert.severity, "message": alert.message}
        return {"alert": False}

    async def check_budget(self, org_id: str, current_spend: float, budget: float) -> dict:
        utilization = current_spend / max(budget, 1)
        if utilization > 0.9:
            self._counter += 1
            self._alerts.append(Alert(id=f"alert_{self._counter}", alert_type="budget", severity="critical", message=f"Budget at {utilization*100:.0f}% ($${current_spend:.0f} of ${budget:.0f})", metric="budget", value=current_spend, threshold=budget))
            return {"alert": True, "severity": "critical", "utilization": round(utilization * 100, 1)}
        elif utilization > 0.75:
            return {"alert": True, "severity": "warning", "utilization": round(utilization * 100, 1)}
        return {"alert": False, "utilization": round(utilization * 100, 1)}

    async def check_anomaly(self, metric_name: str, current_value: float, historical_avg: float, std_dev: float) -> dict:
        if std_dev == 0:
            return {"anomaly": False}
        z_score = (current_value - historical_avg) / std_dev
        if abs(z_score) > 2:
            self._counter += 1
            self._alerts.append(Alert(id=f"alert_{self._counter}", alert_type="anomaly", severity="warning", message=f"Anomaly detected in {metric_name}: {current_value:.1f} (expected: {historical_avg:.1f})", metric=metric_name, value=current_value, threshold=historical_avg))
            return {"anomaly": True, "z_score": round(z_score, 2), "severity": "warning" if abs(z_score) < 3 else "critical"}
        return {"anomaly": False, "z_score": round(z_score, 2)}

    def get_alerts(self, severity: str | None = None, limit: int = 20) -> list[dict]:
        alerts = self._alerts
        if severity:
            alerts = [a for a in alerts if a.severity == severity]
        return [{"id": a.id, "type": a.alert_type, "severity": a.severity, "message": a.message, "timestamp": a.created_at.isoformat()} for a in alerts[-limit:]]

    def get_alert_stats(self) -> dict:
        severities = {}
        for a in self._alerts:
            severities[a.severity] = severities.get(a.severity, 0) + 1
        return {"total_alerts": len(self._alerts), "by_severity": severities}

"""Sensor Intelligence — Process IoT signals, environmental data, device telemetry."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class SensorEvent:
    sensor_id: str
    event_type: str
    value: float
    unit: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SensorIntelligence:
    def __init__(self):
        self._events: list[SensorEvent] = []
        self._sensor_status: dict[str, dict] = {}

    async def process_event(self, sensor_id: str, event_type: str, value: float, unit: str) -> dict:
        event = SensorEvent(sensor_id=sensor_id, event_type=event_type, value=value, unit=unit)
        self._events.append(event)

        self._sensor_status[sensor_id] = {
            "last_event": event_type,
            "last_value": value,
            "unit": unit,
            "timestamp": event.timestamp.isoformat(),
        }

        anomalies = []
        if event_type == "temperature" and (value > 40 or value < 0):
            anomalies.append({"sensor": sensor_id, "type": "temperature_anomaly", "value": value})
        elif event_type == "humidity" and (value > 90 or value < 10):
            anomalies.append({"sensor": sensor_id, "type": "humidity_anomaly", "value": value})

        return {"processed": True, "anomalies": anomalies}

    def get_sensor_status(self) -> dict:
        return self._sensor_status

    def get_recent_events(self, limit: int = 20) -> list[dict]:
        return [{"sensor": e.sensor_id, "type": e.event_type, "value": e.value, "unit": e.unit} for e in self._events[-limit:]]

    def get_stats(self) -> dict:
        sensors = set(e.sensor_id for e in self._events)
        return {"total_events": len(self._events), "unique_sensors": len(sensors)}

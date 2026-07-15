"""Analytics Exporter — CSV/JSON export for warehouse integration."""
import json
import csv
import io
from datetime import datetime, timezone
from app.analytics.events import AnalyticsEvent


def export_events_json(events: list[AnalyticsEvent]) -> str:
    return json.dumps([
        {
            "event_id": e.event_id,
            "event_type": e.event_type,
            "user_id": e.user_id,
            "organization_id": e.organization_id,
            "timestamp": e.timestamp.isoformat(),
            "properties": e.properties,
            "context": e.context,
        }
        for e in events
    ], indent=2)


def export_events_csv(events: list[AnalyticsEvent]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["event_id", "event_type", "user_id", "organization_id", "timestamp", "properties"])
    for e in events:
        writer.writerow([e.event_id, e.event_type, e.user_id, e.organization_id, e.timestamp.isoformat(), json.dumps(e.properties)])
    return output.getvalue()

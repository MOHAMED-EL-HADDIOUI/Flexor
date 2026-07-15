"""Report Builder — Drag-and-drop widgets, saved reports, scheduled reports."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ReportWidget:
    widget_type: str
    title: str
    config: dict


@dataclass
class SavedReport:
    id: str
    name: str
    widgets: list[ReportWidget]
    schedule: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ReportBuilder:
    def __init__(self):
        self._reports: dict[str, SavedReport] = {}
        self._counter = 0

    async def create_report(self, name: str, widgets: list[dict], schedule: str = "") -> dict:
        self._counter += 1
        report_widgets = [ReportWidget(widget_type=w.get("type", "chart"), title=w.get("title", ""), config=w.get("config", {})) for w in widgets]
        report = SavedReport(id=f"rpt_{self._counter}", name=name, widgets=report_widgets, schedule=schedule)
        self._reports[report.id] = report
        return {"report_id": report.id, "name": name, "widgets": len(widgets), "schedule": schedule}

    async def add_widget(self, report_id: str, widget: dict) -> dict:
        report = self._reports.get(report_id)
        if not report:
            return {"error": "Report not found"}
        report.widgets.append(ReportWidget(widget_type=widget.get("type", "chart"), title=widget.get("title", ""), config=widget.get("config", {})))
        return {"report_id": report_id, "widgets": len(report.widgets)}

    async def export_report(self, report_id: str, format: str) -> dict:
        report = self._reports.get(report_id)
        if not report:
            return {"error": "Report not found"}
        return {"report_id": report_id, "format": format, "widgets": len(report.widgets), "status": "exported"}

    def list_reports(self) -> list[dict]:
        return [{"id": r.id, "name": r.name, "widgets": len(r.widgets), "schedule": r.schedule} for r in self._reports.values()]

    def get_report(self, report_id: str) -> dict | None:
        report = self._reports.get(report_id)
        if not report:
            return None
        return {"id": report.id, "name": report.name, "widgets": [{"type": w.widget_type, "title": w.title} for w in report.widgets], "schedule": report.schedule}

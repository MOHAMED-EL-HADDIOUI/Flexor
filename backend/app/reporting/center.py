"""Reporting Center — Generate productivity, project, AI usage, team reports."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Report:
    id: str
    report_type: str
    title: str
    data: dict
    format: str = "json"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ReportingCenter:
    def __init__(self):
        self._reports: list[Report] = []
        self._counter = 0

    async def generate_report(self, report_type: str, data: dict, format: str = "json") -> dict:
        self._counter += 1
        titles = {
            "productivity": "Productivity Report",
            "project": "Project Report",
            "ai_usage": "AI Usage Report",
            "team_performance": "Team Performance Report",
            "learning": "Learning Report",
            "executive": "Executive Summary",
        }
        report = Report(id=f"rpt_{self._counter}", report_type=report_type, title=titles.get(report_type, f"{report_type.title()} Report"), data=data, format=format)
        self._reports.append(report)
        return {"report_id": report.id, "title": report.title, "format": format}

    async def export_report(self, report_id: str, export_format: str) -> dict:
        report = next((r for r in self._reports if r.id == report_id), None)
        if not report:
            return {"error": "Report not found"}

        if export_format == "pdf":
            return {"report_id": report_id, "format": "pdf", "content": f"PDF export of {report.title}"}
        elif export_format == "excel":
            return {"report_id": report_id, "format": "excel", "content": f"Excel export of {report.title}"}
        elif export_format == "csv":
            return {"report_id": report_id, "format": "csv", "content": f"CSV export of {report.title}"}
        return {"report_id": report_id, "format": export_format, "content": f"Export of {report.title}"}

    def get_reports(self, report_type: str | None = None) -> list[dict]:
        reports = self._reports
        if report_type:
            reports = [r for r in reports if r.report_type == report_type]
        return [{"id": r.id, "type": r.report_type, "title": r.title, "format": r.format, "created_at": r.created_at.isoformat()} for r in reports[-20:]]

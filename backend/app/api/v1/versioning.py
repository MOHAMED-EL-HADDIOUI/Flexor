"""API Versioning — Version management and deprecation policy."""
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class APIVersion:
    version: str
    status: str  # active, deprecated, sunset
    released_at: datetime
    sunset_at: datetime | None = None


VERSION_REGISTRY = {
    "v1": APIVersion(version="v1", status="active", released_at=datetime(2024, 1, 1, tzinfo=timezone.utc)),
    "v2": APIVersion(version="v2", status="planned", released_at=datetime(2025, 1, 1, tzinfo=timezone.utc)),
}


def get_version_info(version: str) -> dict | None:
    v = VERSION_REGISTRY.get(version)
    if not v:
        return None
    return {
        "version": v.version,
        "status": v.status,
        "released_at": v.released_at.isoformat(),
        "sunset_at": v.sunset_at.isoformat() if v.sunset_at else None,
    }


def check_deprecation(version: str) -> dict:
    v = VERSION_REGISTRY.get(version)
    if not v:
        return {"deprecated": False, "message": "Unknown version"}
    if v.status == "sunset":
        return {"deprecated": True, "message": f"Version {version} has been sunset"}
    if v.status == "deprecated":
        return {"deprecated": True, "message": f"Version {version} is deprecated. Please migrate to latest."}
    return {"deprecated": False, "message": f"Version {version} is active"}

"""Cursor Pagination — Production pagination for large datasets."""
from dataclasses import dataclass
from typing import Any
import base64
import json


@dataclass
class PageInfo:
    next_cursor: str | None
    has_more: bool
    total_count: int


def encode_cursor(data: dict) -> str:
    return base64.urlsafe_b64encode(json.dumps(data, default=str).encode()).decode()


def decode_cursor(cursor: str) -> dict:
    return json.loads(base64.urlsafe_b64decode(cursor.encode()).decode())


def paginate(items: list[Any], cursor: str | None = None, limit: int = 20) -> dict:
    if cursor:
        cursor_data = decode_cursor(cursor)
        start_idx = cursor_data.get("index", 0)
    else:
        start_idx = 0

    end_idx = start_idx + limit
    page_items = items[start_idx:end_idx]
    has_more = end_idx < len(items)
    next_cursor = encode_cursor({"index": end_idx}) if has_more else None

    return {
        "items": page_items,
        "page_info": {
            "next_cursor": next_cursor,
            "has_more": has_more,
            "total_count": len(items),
        },
    }

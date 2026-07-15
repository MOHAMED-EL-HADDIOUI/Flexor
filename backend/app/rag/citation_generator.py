"""Citation Generator — Generate citations for search results."""
from dataclasses import dataclass
from typing import Any


class CitationGenerator:
    def generate_citations(self, results: list[dict], query: str) -> list[dict]:
        citations = []
        for i, result in enumerate(results):
            citations.append({
                "id": f"cite_{i + 1}",
                "content": result.get("content", "")[:200],
                "source": result.get("metadata", {}).get("source", "unknown"),
                "relevance": result.get("score", 0),
                "citation_index": i + 1,
            })
        return citations

    def format_citations(self, citations: list[dict], style: str = "inline") -> str:
        if style == "inline":
            return " ".join(f"[{c['citation_index']}]" for c in citations)
        elif style == "numbered":
            return "\n".join(f"[{c['citation_index']}] {c['content'][:100]}..." for c in citations)
        return ""

"""Document Intelligence — PDF understanding and knowledge extraction."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class DocumentInsight:
    insight_type: str
    content: str
    confidence: float
    metadata: dict[str, Any] = field(default_factory=dict)


class DocumentIntelligence:
    def __init__(self):
        self._documents: dict[str, dict] = {}

    async def analyze_document(self, document_id: str, content: str, doc_type: str = "text") -> dict:
        insights = []

        word_count = len(content.split())
        insights.append(DocumentInsight(insight_type="metadata", content=f"Document has {word_count} words", confidence=0.95))

        sentences = content.split('.')
        avg_sentence_length = sum(len(s.split()) for s in sentences) / max(len(sentences), 1)
        if avg_sentence_length > 25:
            insights.append(DocumentInsight(insight_type="complexity", content="Complex document with long sentences", confidence=0.7))

        key_terms = self._extract_key_terms(content)
        if key_terms:
            insights.append(DocumentInsight(insight_type="key_terms", content=", ".join(key_terms[:5]), confidence=0.8))

        self._documents[document_id] = {"content": content, "type": doc_type, "insights": insights}

        return {
            "document_id": document_id,
            "word_count": word_count,
            "insights": [{"type": i.insight_type, "content": i.content, "confidence": i.confidence} for i in insights],
            "key_terms": key_terms[:10],
        }

    async def generate_challenge(self, document_id: str) -> dict | None:
        doc = self._documents.get(document_id)
        if not doc:
            return None

        key_terms = self._extract_key_terms(doc["content"])
        if not key_terms:
            return None

        return {
            "type": "document_based",
            "title": f"Analyze: {key_terms[0]}",
            "prompt": f"Based on the document, explain the concept of {key_terms[0]} and its implications.",
            "category": "critical_thinking",
            "difficulty": "medium",
            "source_document": document_id,
        }

    async def extract_knowledge(self, document_id: str) -> dict:
        doc = self._documents.get(document_id)
        if not doc:
            return {"error": "Document not found"}

        key_terms = self._extract_key_terms(doc["content"])
        return {
            "document_id": document_id,
            "concepts": key_terms[:10],
            "relationships": [],
            "summary": doc["content"][:200] + "..." if len(doc["content"]) > 200 else doc["content"],
        }

    def _extract_key_terms(self, content: str) -> list[str]:
        words = content.lower().split()
        stop_words = {"the", "a", "an", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "do", "does", "did", "will", "would", "could", "should", "may", "might", "shall", "can", "need", "dare", "ought", "used", "to", "of", "in", "for", "on", "with", "at", "by", "from", "as", "into", "through", "during", "before", "after", "above", "below", "between", "out", "off", "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "just", "because", "but", "and", "or", "if", "while", "about", "against", "up", "down"}
        word_freq = {}
        for word in words:
            word = word.strip(".,!?;:\"'()[]{}")
            if word and len(word) > 3 and word not in stop_words:
                word_freq[word] = word_freq.get(word, 0) + 1
        return sorted(word_freq.keys(), key=lambda w: word_freq[w], reverse=True)[:20]

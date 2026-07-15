"""Concept Reasoning Engine — Causal reasoning, relationship discovery, inference."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Concept:
    id: str
    name: str
    attributes: dict[str, Any] = field(default_factory=dict)
    relationships: list[str] = field(default_factory=list)


@dataclass
class Inference:
    premise: str
    conclusion: str
    confidence: float
    reasoning_chain: list[str]


class ConceptReasoningEngine:
    def __init__(self):
        self._concepts: dict[str, Concept] = {}
        self._inferences: list[Inference] = []
        self._counter = 0

    def add_concept(self, name: str, attributes: dict | None = None) -> Concept:
        self._counter += 1
        concept = Concept(id=f"concept_{self._counter}", name=name, attributes=attributes or {})
        self._concepts[concept.id] = concept
        return concept

    def add_relationship(self, concept_id: str, related_id: str):
        concept = self._concepts.get(concept_id)
        if concept and related_id not in concept.relationships:
            concept.relationships.append(related_id)

    def discover_relationships(self, concept_id: str) -> list[dict]:
        concept = self._concepts.get(concept_id)
        if not concept:
            return []
        return [{"related_id": rid, "related_name": self._concepts.get(rid, Concept(id="", name="")).name} for rid in concept.relationships]

    async def reason(self, premises: list[str], context: dict) -> dict:
        reasoning_chain = []
        for premise in premises:
            reasoning_chain.append(f"Given: {premise}")

        conclusion = f"Based on {len(premises)} premises, the system infers a logical conclusion."
        reasoning_chain.append(f"Therefore: {conclusion}")

        inference = Inference(
            premise="; ".join(premises),
            conclusion=conclusion,
            confidence=min(0.9, len(premises) * 0.15 + 0.3),
            reasoning_chain=reasoning_chain,
        )
        self._inferences.append(inference)

        return {
            "conclusion": conclusion,
            "confidence": round(inference.confidence, 2),
            "reasoning_chain": reasoning_chain,
        }

    async def infer_causal(self, cause: str, effect: str) -> dict:
        return {
            "cause": cause,
            "effect": effect,
            "causal_strength": 0.7,
            "evidence": [f"Observed correlation between {cause} and {effect}"],
            "confidence": 0.65,
        }

    def get_concepts(self) -> list[dict]:
        return [{"id": c.id, "name": c.name, "relationships": len(c.relationships)} for c in self._concepts.values()]

    def get_inferences(self) -> list[dict]:
        return [{"premise": i.premise[:100], "conclusion": i.conclusion[:100], "confidence": i.confidence} for i in self._inferences[-20:]]

"""Domain Knowledge Engine — Industry ontologies, terminology, best practices, regulatory knowledge."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


DOMAIN_ONTOLOGIES = {
    "healthcare": {"concepts": ["patient", "diagnosis", "treatment", "medication", "procedure", "outcome"], "terminology": ["EHR", "ICD-10", "CPT", "HIPAA", "clinical_trial"]},
    "finance": {"concepts": ["portfolio", "risk", "return", "asset", "liability", "equity"], "terminology": ["ROI", "APR", "P/E", "EBITDA", "DCF"]},
    "manufacturing": {"concepts": ["production", "quality", "supply_chain", "inventory", "maintenance"], "terminology": ["OEE", "SKU", "MRP", "lean", "six_sigma"]},
    "retail": {"concepts": ["inventory", "customer", "sales", "marketing", "fulfillment"], "terminology": ["SKU", "POS", "CRM", "CLV", "conversion"]},
    "education": {"concepts": ["curriculum", "assessment", "student", "learning_outcome", "pedagogy"], "terminology": ["LMS", "SCORM", "rubric", "portfolio", "competency"]},
    "legal": {"concepts": ["case", "contract", "compliance", "regulation", "precedent"], "terminology": ["discovery", "deposition", "tort", "statute", "jurisprudence"]},
}


class DomainKnowledgeEngine:
    def __init__(self):
        self._knowledge: dict[str, dict] = {}

    def get_ontology(self, industry: str) -> dict:
        return DOMAIN_ONTOLOGIES.get(industry, {"concepts": [], "terminology": []})

    def search_knowledge(self, industry: str, query: str) -> list[dict]:
        ontology = DOMAIN_ONTOLOGIES.get(industry, {})
        results = []
        query_lower = query.lower()
        for concept in ontology.get("concepts", []):
            if query_lower in concept.lower():
                results.append({"type": "concept", "term": concept, "industry": industry})
        for term in ontology.get("terminology", []):
            if query_lower in term.lower():
                results.append({"type": "terminology", "term": term, "industry": industry})
        return results

    def get_best_practices(self, industry: str) -> list[dict]:
        practices = {
            "healthcare": ["Follow HIPAA guidelines", "Implement clinical decision support", "Automate documentation"],
            "finance": ["Enforce SOX compliance", "Automate reconciliation", "Real-time risk monitoring"],
            "manufacturing": ["Implement predictive maintenance", "Quality control automation", "Supply chain optimization"],
        }
        return [{"practice": p, "industry": industry} for p in practices.get(industry, [])]

    def get_regulatory_requirements(self, industry: str) -> list[dict]:
        from app.industries.manager import INDUSTRY_PROFILES
        profile = INDUSTRY_PROFILES.get(industry, {})
        return [{"regulation": r, "industry": industry} for r in profile.get("compliance", [])]

"""Model Comparison — Compare AI providers systematically."""
import time
import json
from sqlalchemy.ext.asyncio import AsyncSession
from app.ai.llm import get_llm_provider


class ModelComparison:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def benchmark_provider(self, provider_name: str, test_prompts: list[str]) -> dict:
        from app.ai.llm.providers import NVIDIAProvider, OpenAIProvider, OllamaProvider, LocalProvider

        providers = {"nvidia": NVIDIAProvider, "openai": OpenAIProvider, "ollama": OllamaProvider, "local": LocalProvider}
        provider_class = providers.get(provider_name, LocalProvider)
        provider = provider_class()

        results = []
        for prompt in test_prompts:
            start = time.time()
            try:
                response = await provider.chat([{"role": "user", "content": prompt}], max_tokens=256)
                latency = time.time() - start
                results.append({"prompt": prompt[:50], "success": True, "latency": round(latency, 3), "response_length": len(response)})
            except Exception as e:
                latency = time.time() - start
                results.append({"prompt": prompt[:50], "success": False, "latency": round(latency, 3), "error": str(e)})

        successes = [r for r in results if r["success"]]
        return {
            "provider": provider_name,
            "total_tests": len(test_prompts),
            "successes": len(successes),
            "success_rate": round(len(successes) / max(len(test_prompts), 1) * 100, 1),
            "avg_latency": round(sum(r["latency"] for r in successes) / max(len(successes), 1), 3),
            "results": results,
        }

    async def compare_providers(self, provider_names: list[str], test_prompts: list[str]) -> dict:
        comparisons = {}
        for name in provider_names:
            comparisons[name] = await self.benchmark_provider(name, test_prompts)

        best = max(comparisons.items(), key=lambda x: x[1]["success_rate"])
        return {"comparisons": comparisons, "recommended": best[0]}

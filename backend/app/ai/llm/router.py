"""LLM Router — Provider selection based on configuration."""
from app.core.config import get_settings
from app.ai.llm.providers import LLMProvider, NVIDIAProvider, OpenAIProvider, OllamaProvider, LocalProvider


def get_llm_provider() -> LLMProvider:
    """Get the configured LLM provider."""
    settings = get_settings()
    provider_name = getattr(settings, "LLM_PROVIDER", "nvidia").lower()

    providers = {
        "nvidia": NVIDIAProvider,
        "openai": OpenAIProvider,
        "ollama": OllamaProvider,
    }

    provider_class = providers.get(provider_name, LocalProvider)
    return provider_class()

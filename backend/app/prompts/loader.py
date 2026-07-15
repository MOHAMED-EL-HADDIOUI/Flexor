"""Prompt Loader — Load and render prompt templates from markdown files."""
import os
from pathlib import Path

PROMPTS_DIR = Path(__file__).parent


def load_prompt(name: str) -> str:
    """Load a prompt template by name (without .md extension)."""
    prompt_file = PROMPTS_DIR / f"{name}.md"
    if not prompt_file.exists():
        raise FileNotFoundError(f"Prompt template '{name}' not found at {prompt_file}")
    return prompt_file.read_text(encoding="utf-8")


def render_prompt(name: str, **kwargs) -> str:
    """Load and render a prompt template with variable substitution."""
    template = load_prompt(name)
    for key, value in kwargs.items():
        template = template.replace(f"{{{key}}}", str(value))
    return template

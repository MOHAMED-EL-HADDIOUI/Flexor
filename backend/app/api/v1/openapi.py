"""OpenAPI Configuration — Production API documentation."""
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi


def custom_openapi(app: FastAPI):
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Flexor API",
        version="17.0.0",
        description="Autonomous Intelligence Civilization Infrastructure API",
        routes=app.routes,
    )

    openapi_schema["info"]["x-logo"] = {
        "url": "https://flexor.ai/logo.png"
    }

    openapi_schema["servers"] = [
        {"url": "http://localhost:8000", "description": "Development"},
        {"url": "https://api.flexor.ai", "description": "Production"},
    ]

    app.openapi_schema = openapi_schema
    return app.openapi_schema

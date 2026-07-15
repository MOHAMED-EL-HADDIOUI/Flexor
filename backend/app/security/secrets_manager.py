"""Secrets Manager — Secure secrets storage and retrieval."""
from dataclasses import dataclass
from typing import Any
import hashlib
import os


class SecretsManager:
    def __init__(self):
        self._secrets: dict[str, str] = {}

    def set_secret(self, name: str, value: str):
        self._secrets[name] = value

    def get_secret(self, name: str, default: str = "") -> str:
        return self._secrets.get(name, os.environ.get(name, default))

    def get_secret_hash(self, name: str) -> str:
        value = self.get_secret(name)
        return hashlib.sha256(value.encode()).hexdigest() if value else ""

    def list_secrets(self) -> list[str]:
        return list(self._secrets.keys())

    def delete_secret(self, name: str):
        self._secrets.pop(name, None)

    def rotate_secret(self, name: str, new_value: str):
        old_hash = self.get_secret_hash(name)
        self.set_secret(name, new_value)
        return {"rotated": True, "old_hash": old_hash, "new_hash": self.get_secret_hash(name)}


secrets_manager = SecretsManager()

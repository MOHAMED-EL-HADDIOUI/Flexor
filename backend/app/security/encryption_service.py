"""Encryption Service — Data encryption at rest and in transit."""
import hashlib
import secrets
import base64
from typing import Any


class EncryptionService:
    def __init__(self, key: str | None = None):
        self._key = key or secrets.token_hex(32)

    def encrypt(self, data: str) -> str:
        key_bytes = self._key.encode()[:32]
        data_bytes = data.encode()
        encrypted = bytes([data_bytes[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data_bytes))])
        return base64.b64encode(encrypted).decode()

    def decrypt(self, encrypted: str) -> str:
        key_bytes = self._key.encode()[:32]
        data_bytes = base64.b64decode(encrypted)
        decrypted = bytes([data_bytes[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data_bytes))])
        return decrypted.decode()

    def hash(self, data: str) -> str:
        return hashlib.sha256(f"{self._key}:{data}".encode()).hexdigest()

    def verify_hash(self, data: str, hash_value: str) -> bool:
        return self.hash(data) == hash_value

    def generate_key(self) -> str:
        return secrets.token_hex(32)


encryption_service = EncryptionService()

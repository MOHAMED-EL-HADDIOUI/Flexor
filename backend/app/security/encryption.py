"""Encryption Service — Data encryption and decryption."""
import hashlib
import secrets
from typing import Any


class EncryptionService:
    def __init__(self, key: str | None = None):
        self._key = key or secrets.token_hex(32)

    def hash_data(self, data: str) -> str:
        return hashlib.sha256(f"{self._key}:{data}".encode()).hexdigest()

    def verify_hash(self, data: str, hash_value: str) -> bool:
        return self.hash_data(data) == hash_value

    def encrypt_simple(self, data: str) -> str:
        import base64
        key_bytes = self._key.encode()[:32]
        data_bytes = data.encode()
        encrypted = bytes([data_bytes[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data_bytes))])
        return base64.b64encode(encrypted).decode()

    def decrypt_simple(self, encrypted: str) -> str:
        import base64
        key_bytes = self._key.encode()[:32]
        data_bytes = base64.b64decode(encrypted)
        decrypted = bytes([data_bytes[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data_bytes))])
        return decrypted.decode()

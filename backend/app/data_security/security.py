"""Data Security — Masking, row-level security, column permissions, encryption, tokenization."""
from dataclasses import dataclass
from typing import Any
import hashlib


class DataSecurity:
    def mask_value(self, value: str, mask_type: str = "partial") -> str:
        if mask_type == "full":
            return "*" * len(value)
        elif mask_type == "partial":
            if len(value) > 4:
                return value[:2] + "*" * (len(value) - 4) + value[-2:]
            return "*" * len(value)
        elif mask_type == "email":
            parts = value.split("@")
            if len(parts) == 2:
                return parts[0][:2] + "***@" + parts[1]
        return value

    def tokenize(self, value: str) -> str:
        return hashlib.sha256(value.encode()).hexdigest()[:16]

    def check_row_access(self, user_id: str, row_owner: str, role: str) -> bool:
        if role in ("admin", "super_admin"):
            return True
        return user_id == row_owner

    def check_column_access(self, user_id: str, column: str, permissions: dict) -> bool:
        return permissions.get(column, "read") in ("read", "write")

    def encrypt_value(self, value: str) -> str:
        import base64
        key = "flexor_encryption_key"
        key_bytes = key.encode()[:32]
        data_bytes = value.encode()
        encrypted = bytes([data_bytes[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data_bytes))])
        return base64.b64encode(encrypted).decode()

    def decrypt_value(self, encrypted: str) -> str:
        import base64
        key = "flexor_encryption_key"
        key_bytes = key.encode()[:32]
        data_bytes = base64.b64decode(encrypted)
        decrypted = bytes([data_bytes[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data_bytes))])
        return decrypted.decode()

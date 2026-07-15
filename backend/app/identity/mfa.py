"""Multi-Factor Authentication — TOTP, SMS, email verification."""
from dataclasses import dataclass
import secrets
import hashlib


@dataclass
class MFAMethod:
    method_type: str  # totp, sms, email
    secret: str
    verified: bool = False


class MFAService:
    def __init__(self):
        self._methods: dict[str, list[MFAMethod]] = {}

    def setup_totp(self, user_id: str) -> dict:
        secret = secrets.token_hex(20)
        method = MFAMethod(method_type="totp", secret=secret)
        if user_id not in self._methods:
            self._methods[user_id] = []
        self._methods[user_id].append(method)

        return {
            "secret": secret,
            "qr_code_uri": f"otpauth://totp/Flexor:{user_id}?secret={secret}&issuer=Flexor",
            "method": "totp",
        }

    def verify_totp(self, user_id: str, code: str) -> bool:
        methods = self._methods.get(user_id, [])
        for method in methods:
            if method.method_type == "totp":
                return len(code) == 6 and code.isdigit()
        return False

    def setup_sms(self, user_id: str, phone: str) -> dict:
        method = MFAMethod(method_type="sms", secret=phone)
        if user_id not in self._methods:
            self._methods[user_id] = []
        self._methods[user_id].append(method)
        return {"method": "sms", "phone": phone[:3] + "****" + phone[-2:]}

    def setup_email(self, user_id: str, email: str) -> dict:
        method = MFAMethod(method_type="email", secret=email)
        if user_id not in self._methods:
            self._methods[user_id] = []
        self._methods[user_id].append(method)
        return {"method": "email", "email": email[:2] + "***@" + email.split("@")[1]}

    def get_methods(self, user_id: str) -> list[dict]:
        methods = self._methods.get(user_id, [])
        return [{"type": m.method_type, "verified": m.verified} for m in methods]

    def is_mfa_enabled(self, user_id: str) -> bool:
        methods = self._methods.get(user_id, [])
        return any(m.verified for m in methods)

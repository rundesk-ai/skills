import hashlib
import hmac

ADDRESS = "https://lost.example.com/claims"


def _signature(key: bytes, claim_id: int) -> str:
    return hmac.new(key, str(claim_id).encode(), hashlib.sha256).hexdigest()


def make(key: bytes, claim_id: int) -> str:
    return f"{ADDRESS}/{claim_id}/{_signature(key, claim_id)}"


def valid(key: bytes, claim_id: int, signature: str) -> bool:
    return hmac.compare_digest(_signature(key, claim_id).encode(), signature.encode("utf-8", "replace"))

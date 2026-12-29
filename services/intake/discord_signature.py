from nacl.exceptions import BadSignatureError
from nacl.signing import VerifyKey


def is_from_discord(
    public_key: str, signature: str, sent_at: str, message: bytes
) -> bool:
    """Return True only if Discord stamped this exact time and message."""
    stamp_sample = VerifyKey(bytes.fromhex(public_key))

    try:
        mark = bytes.fromhex(signature)
        stamp_sample.verify(sent_at.encode() + message, mark)
        return True
    except (BadSignatureError, ValueError):
        return False

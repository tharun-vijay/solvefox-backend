import json

from services.intake.discord_signature import is_from_discord

PING = 1
PONG = {"type": 1}


def answer_discord(
    public_key: str, signature: str, sent_at: str, message: bytes
) -> tuple[int, dict]:
    """Check the seal first, then answer Discord's message."""
    if not is_from_discord(public_key, signature, sent_at, message):
        return 401, {"error": "bad signature"}

    letter = json.loads(message)
    if letter["type"] == PING:
        return 200, PONG

    return 400, {"error": "unknown message type"}
        

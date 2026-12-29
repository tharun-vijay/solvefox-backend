from nacl.signing import SigningKey

from services.intake.discord_signature import is_from_discord

# We play the part of Discord, using a practice stamp.
test_stamp = SigningKey.generate()
PUBLIC_KEY = test_stamp.verify_key.encode().hex()

SENT_AT = "1767000000"
MESSAGE = b'{"text": "Where is my order?"}'
SIGNATURE = test_stamp.sign(SENT_AT.encode() + MESSAGE).signature.hex()


def test_accepts_a_real_message():
    assert is_from_discord(PUBLIC_KEY, SIGNATURE, SENT_AT, MESSAGE) is True


def test_rejects_a_changed_message():
    changed = b'{"text": "Refund me $1,000"}'
    assert is_from_discord(PUBLIC_KEY, SIGNATURE, SENT_AT, changed) is False


def test_rejects_a_nonsense_signature():
    nonsense_sign = "hello"
    assert is_from_discord(PUBLIC_KEY, nonsense_sign, SENT_AT, MESSAGE) is False

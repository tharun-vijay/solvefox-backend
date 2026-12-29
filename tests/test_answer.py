from nacl.signing import SigningKey

from services.intake.answer import answer_discord

# We play the part of Discord again, with a practice stamp.
test_stamp = SigningKey.generate()
PUBLIC_KEY = test_stamp.verify_key.encode().hex()

SENT_AT = "1767000000"
PING = b'{"type": 1}'


def test_answers_a_real_ping():
    signature = test_stamp.sign(SENT_AT.encode() + PING).signature.hex()
    status, reply = answer_discord(PUBLIC_KEY, signature, SENT_AT, PING)
    assert status == 200
    assert reply == {"type": 1}


def test_refuses_a_fake_ping():
    stranger_stamp = SigningKey.generate()
    signature = stranger_stamp.sign(SENT_AT.encode() + PING).signature.hex()
    status, _ = answer_discord(PUBLIC_KEY, signature, SENT_AT, PING)
    assert status == 401


def test_says_it_cannot_use_an_unknown_type():
    unkonwn = b'{"type": 99}'
    signature = test_stamp.sign(SENT_AT.encode() + unkonwn).signature.hex()
    status, _ = answer_discord(PUBLIC_KEY, signature, SENT_AT, unkonwn)
    assert status == 400



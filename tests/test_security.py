import pytest
from sut.security import validate_password


def test_validate_password_ok():
    ok, reason = validate_password("GoodPass#123")
    assert ok is True
    assert reason == "ok"


@pytest.mark.parametrize(
    "pw, expected_reason",
    [
        (None, "password is None"),
        ("short1A#", "too short"),
        ("alllowercase#123", "missing uppercase"),
        ("ALLUPPERCASE#123", "missing lowercase"),
        ("NoDigitsHere!!!", "missing digit"),
        ("NoSymbols123A", "missing symbol"),
    ],
)
def test_validate_password_failures(pw, expected_reason):
    ok, reason = validate_password(pw)
    assert ok is False
    assert reason == expected_reason

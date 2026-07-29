import pytest

from domain.passwordpolicy import PasswordPolicy


def test_strong_password_passes():
    PasswordPolicy.validate("Hunter2!Secure")


@pytest.mark.parametrize(
    "password",
    [
        "short1!",       # too short
        "alllowercase1!", # missing uppercase
        "ALLUPPERCASE1!", # missing lowercase
        "NoDigitsHere!",  # missing digit
        "NoSpecial123",   # missing special character
    ],
)
def test_weak_passwords_are_rejected(password):
    with pytest.raises(ValueError):
        PasswordPolicy.validate(password)


def test_error_message_lists_missing_requirements():
    with pytest.raises(ValueError, match="uppercase"):
        PasswordPolicy.validate("weak1!")

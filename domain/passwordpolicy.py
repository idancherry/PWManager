import re

MIN_LENGTH = 8

RULES = [
    (re.compile(r".{" + str(MIN_LENGTH) + r",}"), f"be at least {MIN_LENGTH} characters long"),
    (re.compile(r"[a-z]"), "contain a lowercase letter"),
    (re.compile(r"[A-Z]"), "contain an uppercase letter"),
    (re.compile(r"\d"), "contain a digit"),
    (re.compile(r"[^A-Za-z0-9]"), "contain a special character"),
]


class PasswordPolicy:

    @staticmethod
    def validate(password):
        failures = [message for pattern, message in RULES if not pattern.search(password)]
        if failures:
            raise ValueError("Password must " + ", ".join(failures))

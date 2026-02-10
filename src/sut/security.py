def validate_password(pw: str) -> tuple[bool, str]:
    """
    Basic password policy:
    - at least 10 chars
    - contains at least one uppercase letter
    - contains at least one lowercase letter
    - contains at least one digit
    - contains at least one non-alphanumeric character
    Returns (ok, reason).
    """
    if pw is None:
        return False, "password is None"
    if len(pw) < 10:
        return False, "too short"
    if not any(c.islower() for c in pw):
        return False, "missing lowercase"
    if not any(c.isupper() for c in pw):
        return False, "missing uppercase"
    if not any(c.isdigit() for c in pw):
        return False, "missing digit"
    if pw.isalnum():
        return False, "missing symbol"
    return True, "ok"

import re
from django.core.exceptions import ValidationError


class StrongSixCharPasswordValidator:
    """Requires at least 6 characters including letters, numbers, and a special character."""

    def validate(self, password, user=None):
        if len(password) < 6:
            raise ValidationError("Password must be at least 6 characters long.")
        if not re.search(r"[A-Za-z]", password):
            raise ValidationError("Password must contain at least one letter (A-Z or a-z).")
        if not re.search(r"\d", password):
            raise ValidationError("Password must contain at least one number (0-9).")
        if not re.search(r"[^A-Za-z0-9]", password):
            raise ValidationError("Password must contain at least one special character (e.g. @, #, $, %, !, *).")

    def get_help_text(self):
        return "Your password must be at least 6 characters long and include letters, numbers, and at least one special character."

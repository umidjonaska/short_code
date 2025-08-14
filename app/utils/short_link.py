import secrets
import string

def generate_short_code(length: int = 5) -> str:
    chars = string.ascii_letters + string.digits  # abc...XYZ0123
    return ''.join(secrets.choice(chars) for _ in range(length))
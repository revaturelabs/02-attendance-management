import random
import string
from datetime import datetime, timezone


def generate_attendance_number() -> str:
    now = datetime.now(timezone.utc)
    date_part = now.strftime("%Y%m%d")
    random_part = "".join(random.choices(string.digits, k=4))
    return f"ATT-{date_part}-{random_part}"


def generate_id(prefix: str = "ID") -> str:
    now = datetime.now(timezone.utc)
    ts = now.strftime("%Y%m%d%H%M%S")
    random_part = "".join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"{prefix}-{ts}-{random_part}"

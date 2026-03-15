import uuid
from datetime import datetime, timezone


def generate_uuid() -> str:
    """Generate a new UUID4 string."""
    return str(uuid.uuid4())

def get_current_timestamp() -> str:
    """Get current UTC timestamp as ISO format string."""
    return datetime.now(timezone.utc).isoformat()

def safe_get(dictionary: dict, key: str, default=None):
    """Safely get a value from a dictionary."""
    try:
        return dictionary.get(key, default)
    except (AttributeError, TypeError):
        return default
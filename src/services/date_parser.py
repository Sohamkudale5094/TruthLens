from datetime import datetime, timezone

def date_timestamp_format(last_updated_date: str) :

    if not last_updated_date:
        return datetime.now(timezone.utc)

    try:

        normalized = last_updated_date.replace("_", "-")

        return datetime.fromisoformat(normalized).replace(tzinfo=timezone.utc)
    except Exception:

        return datetime.now(timezone.utc)

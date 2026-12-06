
from .models import SafetyAlert


def alert_json(alert):
    return {
        "id": alert.id,
        "title": alert.title,
        "description": alert.description,
        "category": alert.category,
        "severity": alert.severity,
        "location": alert.location,
        "created_at": alert.created_at.isoformat(),
        "expires_at": (
            alert.expires_at.isoformat()
            if alert.expires_at
            else None
        ),
    }

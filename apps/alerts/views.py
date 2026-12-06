
from django.http import JsonResponse

from apps.api.auth import api
from apps.accounts.models import Role
from .models import SafetyAlert
from .serializers import alert_json


MOBILE_ROLES = (Role.CITIZEN, Role.RESPONDER)


@api(["GET"], roles=MOBILE_ROLES)
def alerts_list(request):
    rows = SafetyAlert.objects.filter(
        is_active=True
    ).order_by("-created_at")

    results = [
        alert_json(alert)
        for alert in rows
        if alert.expires_at is None or alert.expires_at > __import__(
            "django.utils.timezone", fromlist=["now"]
        ).now()
    ]

    return JsonResponse({
        "ok": True,
        "results": results,
    })

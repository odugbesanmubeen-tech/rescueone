
from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Q

from apps.api.auth import api
from apps.accounts.models import Role

from .models import SafetyAlert
from .serializers import alert_json


MOBILE_ROLES = (Role.CITIZEN, Role.RESPONDER)


@api(["GET"], roles=MOBILE_ROLES)
def alerts_list(request):
    now = timezone.now()

    rows = SafetyAlert.objects.filter(
        Q(expires_at__isnull=True) | Q(expires_at__gt=now),
        is_active=True,
    ).order_by("-created_at")

    results = [alert_json(alert) for alert in rows]

    return JsonResponse({
        "ok": True,
        "results": results,
    })

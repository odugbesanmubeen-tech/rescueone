
from django.contrib import admin
from .models import SafetyAlert


@admin.register(SafetyAlert)
class SafetyAlertAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "severity",
        "location",
        "is_active",
        "created_at",
        "expires_at",
    )

    list_filter = (
        "category",
        "severity",
        "is_active",
    )

    search_fields = (
        "title",
        "description",
        "location",
    )

    readonly_fields = ("created_at",)

    ordering = ("-created_at",)

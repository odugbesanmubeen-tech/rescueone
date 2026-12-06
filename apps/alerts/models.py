
from django.db import models


class SafetyAlert(models.Model):

    class Category(models.TextChoices):
        TRAFFIC = "TRAFFIC", "Traffic"
        DANGER = "DANGER", "Danger"
        WEATHER = "WEATHER", "Weather"
        GENERAL = "GENERAL", "General Notice"

    class Severity(models.TextChoices):
        LOW = "LOW", "Low"
        MEDIUM = "MEDIUM", "Medium"
        HIGH = "HIGH", "High"
        CRITICAL = "CRITICAL", "Critical"

    title = models.CharField(max_length=200)
    description = models.TextField()

    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.GENERAL,
    )

    severity = models.CharField(
        max_length=20,
        choices=Severity.choices,
        default=Severity.LOW,
    )

    location = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Safety Alert"
        verbose_name_plural = "Safety Alerts"

    def __str__(self):
        return self.title

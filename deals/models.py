from django.db import models
from django.conf import settings
from customers.models import Customer
# Create your models here.

class Deal(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="deals",
    )
    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="deals",
    )

    class Stage(models.TextChoices):
        NEW = "NEW", "Новая"
        QUALIFIED = "QUALIFIED", "Квалифицирована"
        PROPOSAL = "PROPOSAL", "Предложение"
        NEGOTIATION = "NEGOTIATION", "Переговоры"
        WON = "WON", "Выиграна"
        LOST = "LOST", "Проиграна"

    title = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    stage = models.CharField(
        max_length=20,
        choices=Stage.choices,
        default=Stage.NEW,
    )


class DealStageHistory(models.Model):
    deal = models.ForeignKey(Deal, on_delete=models.CASCADE, related_name="stage_history")
    old_stage = models.CharField(max_length=20)
    new_stage = models.CharField(max_length=20)
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="stage_changes"
    )
    created_at = models.DateTimeField(auto_now_add=True)
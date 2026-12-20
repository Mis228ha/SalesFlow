from django.db import models
from django.conf import settings
from customers.models import Customer
from deals.models import Deal


# Create your models here.

class Activity(models.Model):

    class Type(models.TextChoices):
        CALL = "CALL", "Звонок"
        MEETING = "MEETING", "Встреча"
        EMAIL = "EMAIL", "Электронное письмо"
        NOTE = "NOTE", "Заметка"

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="activities")
    deal = models.ForeignKey(Deal, on_delete=models.SET_NULL, null=True, blank=True, related_name="activities")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="activities")
    type = models.CharField(max_length=20, choices=Type.choices)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrator"
        MANAGER = "MANAGER", "Manager"
        SALES_REP = "SALES_REP", "Sales Representative"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.SALES_REP,
    )
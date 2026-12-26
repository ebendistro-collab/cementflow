from django.db import models
from django.contrib.auth.models import AbstractUser


# Custom user model for CementFlow
class User(AbstractUser):

    # Define available business roles
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrator"
        ATTENDANT = "ATTENDANT", "Shop Attendant"

    # Store the user's business role
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.ATTENDANT,
    )

    # Additional fields requested when creating a superuser
    REQUIRED_FIELDS = ["email", "role"]

    # Check whether the user is a shop administrator
    def is_shop_admin(self):
        return self.role == self.Role.ADMIN

    # Check whether the user is a shop attendant
    def is_attendant(self):
        return self.role == self.Role.ATTENDANT

    # Return a readable representation of the user
    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
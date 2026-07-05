"""
accounts/models.py — Custom User Model (TZ 1-bo'lim)

TODO (QADAM 1): CustomUser modelini o'zingiz yozing.
NAMUNA va tushuntirish: README.md -> "QADAM 1".

Talablar (TZ):
  [ ] AbstractUser'dan meros oling
  [ ] email = unique EmailField
  [ ] role  = CharField (choices: student / teacher / admin, default: student)
  [ ] phone_number = CharField (blank bo'lishi mumkin)
  [ ] USERNAME_FIELD = 'email'      -> login EMAIL orqali bo'ladi
  [ ] REQUIRED_FIELDS = ['username']
  [ ] Email orqali user yaratadigan Manager (CustomUserManager) yozing
      (README'dagi namunada create_user / create_superuser bor)
  [ ] __str__ metodi email va role'ni qaytarsin

Yozib bo'lgach:
  1) config/settings.py da AUTH_USER_MODEL qatorini oching
  2) python manage.py makemigrations
  3) python manage.py migrate
"""

# Kerak bo'ladigan importlar (QADAM 1 da ishlatasiz):
# from django.contrib.auth.models import AbstractUser, BaseUserManager


# TODO (QADAM 1): shu yerga CustomUserManager klassini yozing.
# TODO (QADAM 1): shu yerga CustomUser klassini yozing.

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth.base_user import BaseUserManager


class CustomUserManager(BaseUserManager):
    def create_user(self, email, username, password=None, **extra_fields):
        if not email:
            raise ValueError("Email required")

        email = self.normalize_email(email)

        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, username, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", "admin")

        return self.create_user(email, username, password, **extra_fields)


class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ("student", "Student"),
        ("teacher", "Teacher"),
        ("admin", "Admin"),
    )

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")
    phone_number = models.CharField(max_length=20, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.email} ({self.role})"
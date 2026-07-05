"""
courses/models.py — Course modeli (TZ 6-bo'lim)

TODO (QADAM 7): Course modelini o'zingiz yozing.
NAMUNA: README.md -> "QADAM 7".

Talablar (TZ):
  [ ] title       = CharField
  [ ] description = TextField (blank bo'lishi mumkin)
  [ ] created_by  = ForeignKey -> settings.AUTH_USER_MODEL
                    (User'ni to'g'ridan import QILMANG!)
  [ ] created_at  = DateTimeField(auto_now_add=True)
  [ ] updated_at  = DateTimeField(auto_now=True)
  [ ] __str__ -> title

Yozib bo'lgach: makemigrations + migrate.
"""

from django.db import models
from accounts.models import CustomUser

class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
# Kerak bo'ladigan import:
# from django.conf import settings


# TODO (QADAM 7): shu yerga Course klassini yozing.

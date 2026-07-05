"""
accounts/admin.py — CustomUser'ni admin panelga qo'shish.

TODO (QADAM 2): CustomUser'ni admin panelda ro'yxatdan o'tkazing.
NAMUNA: README.md -> "QADAM 2".

Eng sodda varianti bitta qator (namunada bor). Chiroyliroq varianti —
UserAdmin'dan meros olgan klass (namunada u ham bor, tanlang).
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# from .models import CustomUser

# TODO (QADAM 2): shu yerga admin ro'yxatdan o'tkazishni yozing.

admin.site.register(CustomUser, UserAdmin)
"""
accounts/forms.py — Registration form (TZ 2-bo'lim)

TODO (QADAM 3): CustomUserCreationForm klassini o'zingiz yozing.
NAMUNA: README.md -> "QADAM 3".

Talablar (TZ):
  [ ] UserCreationForm'dan meros oling
  [ ] Maydonlar: email (majburiy), first_name, last_name, phone_number
      (password1/password2 UserCreationForm'dan avtomatik keladi)
  [ ] Meta: model = CustomUser
  [ ] Meta: fields = ['email', 'username', 'first_name', 'last_name',
                      'phone_number', 'password1', 'password2']

TODO (QADAM 5, ixtiyoriy): login sahifasida "Username" o'rniga "Email"
yozuvi chiqishi uchun EmailLoginForm yozing (README 5-qadam oxirida namuna).
"""
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

# Kerak bo'ladigan importlar:
# from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# from .models import CustomUser


# TODO (QADAM 3): shu yerga CustomUserCreationForm klassini yozing.

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = [
            "email",
            "username",
            "first_name",
            "last_name",
            "phone_number",
            "password1",
            "password2",
        ]

class EmailLoginForm(AuthenticationForm):
    username = forms.EmailField(label="Email")
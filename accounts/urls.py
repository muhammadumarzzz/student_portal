"""
accounts/urls.py — TZ 8-bo'limdagi manzillar.

TODO (QADAM 4, 5, 6, 10): quyidagi yo'llarni bosqichma-bosqich qo'shasiz.
Har bir qadam uchun NAMUNA README'da:
  QADAM 4  -> register/        (views.register, name='register')
  QADAM 5  -> login/ , logout/ (LoginView, LogoutView)
  QADAM 6  -> profile/         (views.profile, name='profile')
  QADAM 10 -> password-reset/ ... (4 ta tayyor view)

MUHIM: name= qiymatlari aynan quyidagicha bo'lsin (shablonlar shularga
tayanadi): register, login, logout, profile, password_reset,
password_reset_done, password_reset_confirm, password_reset_complete.
"""
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
# Kerak bo'ladigan importlar:
# from django.contrib.auth import views as auth_views
# from . import views

urlpatterns = [
    # # TODO (QADAM 4): register yo'lini shu yerga qo'shing.
    # # TODO (QADAM 5): login va logout yo'llarini shu yerga qo'shing.
    # # TODO (QADAM 6): profile yo'lini shu yerga qo'shing.
    # # TODO (QADAM 10): password reset 4 ta yo'lini shu yerga qo'shing.

    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),

    path("password-reset/", auth_views.PasswordResetView.as_view(), name="password_reset"),
    path("password-reset/done/", auth_views.PasswordResetDoneView.as_view(), name="password_reset_done"),
    path("password-reset-confirm/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(), name="password_reset_confirm"),
    path("password-reset-complete/", auth_views.PasswordResetCompleteView.as_view(), name="password_reset_complete"),

]
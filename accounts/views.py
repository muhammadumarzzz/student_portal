"""
accounts/views.py — register va profile (TZ 2 va 4-bo'limlar)

Login/Logout uchun view YOZILMAYDI — ular Django'ning tayyor
LoginView/LogoutView'lari orqali accounts/urls.py da ulanadi (QADAM 5).
"""
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm


# Kerak bo'ladigan importlar (QADAM 4 va 6 da ochasiz):
# from django.contrib.auth.decorators import login_required
# from .forms import CustomUserCreationForm


def register(request):
    """
    TODO (QADAM 4): ro'yxatdan o'tishni yozing.
    NAMUNA: README.md -> "QADAM 4".

    Ketma-ketlik:
      [ ] POST bo'lsa: forma = CustomUserCreationForm(request.POST)
      [ ] forma.is_valid() bo'lsa: forma.save() va redirect('login')
      [ ] aks holda bo'sh forma yarating
      [ ] 'accounts/register.html' ga {'form': forma} bilan render qiling

    (Pastdagi qator vaqtinchalik — formani yozgach almashtiring.)
    """
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': None})


# TODO (QADAM 6): shu view ustiga @login_required dekoratorini qo'ying.
@login_required
def profile(request):
    """
    TODO (QADAM 6): profil sahifasi (TZ 4-bo'lim).
    NAMUNA: README.md -> "QADAM 6".

      [ ] @login_required qo'ying (yuqoridagi TODO)
      [ ] templates/accounts/profile.html da user ma'lumotlarini chiqaring
          (u yerda ham TODO bor)
    """
    return render(request, 'accounts/profile.html')

@login_required
def home(request):
    return render(request, "home.html")




def register(request):
    return render(request, "accounts/register.html")


@login_required
def profile(request):
    return render(request, "accounts/profile.html")
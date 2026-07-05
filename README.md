# Student Portal — Django Auth, Authorization va Custom User Model

**Uy vazifasi (TZ asosida).** Foydalanuvchilar ro'yxatdan o'tadi, email orqali
tizimga kiradi/chiqadi, profilini ko'radi va rollar (Student / Teacher / Admin)
asosida sahifalarga kira oladi.

> **Bu — STARTER loyiha.** Struktura, sozlamalar, shablonlar skeleti va CSS
> tayyor. **Kodlarni SIZ yozasiz**: fayllar ichida `TODO (QADAM N)` belgilari
> bor, har bir QADAM uchun quyida **NAMUNA** berilgan. Namunaga **qarab**,
> o'z loyihangizga moslab yozing — ko'chirishdan oldin har qatorni tushuning,
> chunki himoyada tushuntirib berasiz.

**Texnologiyalar:** Python · Django · SQLite · HTML · CSS · Django Templates

---

## O'rnatish

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
python manage.py runserver      # loyiha hozirdanoq ishga tushadi (Home sahifa)
```

> `makemigrations` / `migrate` / `createsuperuser` buyruqlarini QADAM 1 dan
> keyin ishlatasiz — chunki avval CustomUser modeli yozilishi kerak.

---

## Qayerda nima bor

| Fayl | Holati |
|---|---|
| `config/settings.py` | Tayyor, ichida 3 ta TODO (QADAM 1, 5, 10) |
| `config/urls.py` | Tayyor |
| `accounts/models.py` | **TODO — QADAM 1** |
| `accounts/admin.py` | **TODO — QADAM 2** |
| `accounts/forms.py` | **TODO — QADAM 3** |
| `accounts/views.py` | **TODO — QADAM 4, 6** |
| `accounts/urls.py` | **TODO — QADAM 4, 5, 6, 10** |
| `courses/models.py`, `admin.py` | **TODO — QADAM 7** |
| `courses/views.py`, `urls.py` | **TODO — QADAM 8** |
| `templates/*` | Skelet tayyor, forma/ro'yxat qismlari TODO |
| `static/css/style.css` | Tayyor |

---

# BAJARISH KETMA-KETLIGI

---

## QADAM 1 — Custom User Model (TZ 1-bo'lim)

**Fayl:** `accounts/models.py`

Talab: `AbstractUser`dan meros, `email` unique va **login email orqali**,
qo'shimcha `role` va `phone_number` maydonlari.

**NAMUNA** (o'qing, tushuning, o'zingiz yozing):

```python
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class CustomUserManager(BaseUserManager):
    """Email asosida user va superuser yaratadi."""

    def create_user(self, email, username, password=None, **extra_fields):
        if not email:
            raise ValueError("Email majburiy.")
        email = self.normalize_email(email)
        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)      # parol XESHLANADI (TZ 10!)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')
        return self.create_user(email, username, password, **extra_fields)


class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    ]

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    phone_number = models.CharField(max_length=20, blank=True)

    USERNAME_FIELD = 'email'          # login EMAIL orqali
    REQUIRED_FIELDS = ['username']

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.email} ({self.role})"
```

> `username`, `first_name`, `last_name`, `password`, `date_joined` —
> bular `AbstractUser`da allaqachon bor, qayta yozilmaydi.

**So'ng:**
1. `config/settings.py` da quyidagi qatorni **oching** (kommentdan chiqaring):
   ```python
   AUTH_USER_MODEL = 'accounts.CustomUser'
   ```
2. Terminalda:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser    # email + username + parol so'raydi
   ```

**Tekshirish:** `runserver` → `/admin/` → superuser email/parol bilan kirasiz.

---

## QADAM 2 — CustomUser'ni admin panelga qo'shish

**Fayl:** `accounts/admin.py`

**NAMUNA** — eng sodda variant:

```python
from django.contrib import admin
from .models import CustomUser

admin.site.register(CustomUser)
```

**NAMUNA** — chiroyli variant (tavsiya, parol maydonlarini to'g'ri boshqaradi):

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['email', 'username', 'role', 'is_staff']
    list_filter = ['role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ("Qo'shimcha", {'fields': ('role', 'phone_number')}),
    )
```

**Tekshirish:** `/admin/` da Users ro'yxatida email, role ustunlari ko'rinadi.

---

## QADAM 3 — Registration form (TZ 2-bo'lim)

**Fayl:** `accounts/forms.py`

Register sahifasida bo'lishi kerak: Email, Username, First name, Last name,
Phone number, Password, Confirm password.

**NAMUNA:**

```python
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    phone_number = forms.CharField(max_length=20, required=False)

    class Meta:
        model = CustomUser
        fields = ['email', 'username', 'first_name', 'last_name',
                  'phone_number', 'password1', 'password2']
```

> `password1` / `password2` (Confirm password) `UserCreationForm`dan
> avtomatik keladi — ularni e'lon qilish shart emas.

---

## QADAM 4 — Register sahifasi (view + url + shablon)

**1) Fayl:** `accounts/views.py` — `register` funksiyasi.

**NAMUNA:**

```python
from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()                  # parol avtomatik xeshlanadi
            return redirect('login')     # TZ: keyin login sahifasiga
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})
```

**2) Fayl:** `accounts/urls.py` — yo'l qo'shing.

**NAMUNA:**

```python
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
]
```

**3) Fayl:** `templates/accounts/register.html` — forma chizing.

**NAMUNA:**

```html
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button class="btn" type="submit">Ro'yxatdan o'tish</button>
</form>
<p>Hisobingiz bormi? <a href="{% url 'login' %}">Kirish</a></p>
```

> `{% csrf_token %}` — **majburiy** (TZ 10). Bo'lmasa 403 xato.
> `login` url'i hali yo'q — QADAM 5 dan keyin havola ishlaydi.

**Tekshirish:** `/accounts/register/` da forma chiqadi, yangi user yaratiladi
(admin panelda ko'rinadi), parol database'da xeshlangan bo'ladi.

---

## QADAM 5 — Login va Logout (TZ 3-bo'lim)

View **yozilmaydi** — Django'ning tayyor `LoginView` / `LogoutView`'i ulanadi.

**1) Fayl:** `accounts/urls.py` — ikkita yo'l qo'shing.

**NAMUNA:**

```python
from django.contrib.auth import views as auth_views

urlpatterns = [
    # ... register ...
    path('login/',
         auth_views.LoginView.as_view(template_name='accounts/login.html'),
         name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
```

**2) Fayl:** `config/settings.py` — TODO joyiga yozing (TZ'da aynan shu):

```python
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'profile'
LOGOUT_REDIRECT_URL = 'login'
```

**3) Fayl:** `templates/accounts/login.html` — forma chizing.

**NAMUNA:**

```html
{% if form.errors %}
    <p class="error">Email yoki parol noto'g'ri.</p>
{% endif %}

<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button class="btn" type="submit">Kirish</button>
</form>

<p><a href="{% url 'password_reset' %}">Parolni unutdingizmi?</a></p>
<p>Hisobingiz yo'qmi? <a href="{% url 'register' %}">Ro'yxatdan o'ting</a></p>
```

> `password_reset` havolasi QADAM 10 dan keyin ishlaydi — vaqtincha
> o'sha qatorni yozmay turishingiz mumkin.

**Ixtiyoriy (bezak):** login formasida "Username" o'rniga "Email" yozuvi
chiqishi uchun `accounts/forms.py` ga:

```python
from django.contrib.auth.forms import AuthenticationForm

class EmailLoginForm(AuthenticationForm):
    username = forms.EmailField(label='Email')
```

va `LoginView.as_view(..., authentication_form=EmailLoginForm)` bering.

**Tekshirish:** email + parol bilan kirasiz → (QADAM 6 dan keyin) profile'ga
yo'naltiradi. Logout → login sahifasiga qaytaradi.

---

## QADAM 6 — Profile sahifasi (TZ 4-bo'lim)

**1) Fayl:** `accounts/views.py` — `profile` view'iga dekorator qo'ying.

**NAMUNA:**

```python
from django.contrib.auth.decorators import login_required


@login_required
def profile(request):
    return render(request, 'accounts/profile.html')
```

**2) Fayl:** `accounts/urls.py`:

```python
path('profile/', views.profile, name='profile'),
```

**3) Fayl:** `templates/accounts/profile.html` — TZ'dagi 7 ta maydon:

**NAMUNA:**

```html
<ul class="profile-list">
    <li><b>Username:</b> {{ user.username }}</li>
    <li><b>Email:</b> {{ user.email }}</li>
    <li><b>First name:</b> {{ user.first_name }}</li>
    <li><b>Last name:</b> {{ user.last_name }}</li>
    <li><b>Phone:</b> {{ user.phone_number }}</li>
    <li><b>Role:</b> {{ user.role }}</li>
    <li><b>Date joined:</b> {{ user.date_joined }}</li>
</ul>
```

**Tekshirish:** login qilmagan holda `/accounts/profile/` ga kirsangiz —
login sahifasiga yo'naltiradi (bu `@login_required` + `LOGIN_URL` ishi).

---

## QADAM 7 — Course modeli (TZ 6-bo'lim)

**Fayl:** `courses/models.py`

**NAMUNA:**

```python
from django.conf import settings
from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,        # User'ni to'g'ridan import qilmang!
        on_delete=models.CASCADE,
        related_name='courses',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
```

**Fayl:** `courses/admin.py`:

```python
from django.contrib import admin
from .models import Course

admin.site.register(Course)
```

**So'ng:**

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## QADAM 8 — Course list va Course create (TZ 5, 8-bo'limlar)

**1) Fayl:** `courses/views.py`

**NAMUNA:**

```python
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Course


@login_required
def course_list(request):
    courses = Course.objects.all().order_by('-created_at')
    return render(request, 'courses/course_list.html', {'courses': courses})


@permission_required('courses.add_course', raise_exception=True)   # TZ 5!
def course_create(request):
    if request.method == 'POST':
        Course.objects.create(
            title=request.POST['title'],
            description=request.POST.get('description', ''),
            created_by=request.user,       # kim yaratdi — MUHIM
        )
        return redirect('course_list')
    return render(request, 'courses/course_form.html')
```

**2) Fayl:** `courses/urls.py`:

```python
urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('create/', views.course_create, name='course_create'),
]
```

**3) Fayl:** `templates/courses/course_list.html`:

**NAMUNA:**

```html
{% if perms.courses.add_course %}
    <a class="btn" href="{% url 'course_create' %}">+ Yangi kurs</a>
{% endif %}

{% if courses %}
    <table>
        <thead><tr><th>Nomi</th><th>Muallif</th><th>Sana</th></tr></thead>
        <tbody>
        {% for course in courses %}
            <tr>
                <td>{{ course.title }}</td>
                <td>{{ course.created_by.username }}</td>
                <td>{{ course.created_at|date:"Y-m-d" }}</td>
            </tr>
        {% endfor %}
        </tbody>
    </table>
{% else %}
    <p>Hozircha kurslar yo'q.</p>
{% endif %}
```

**4) Fayl:** `templates/courses/course_form.html`:

```html
<form method="post">
    {% csrf_token %}
    <p><label>Nomi</label><input type="text" name="title" required></p>
    <p><label>Tavsif</label><textarea name="description"></textarea></p>
    <button class="btn" type="submit">Saqlash</button>
</form>
```

---

## QADAM 9 — Navbar (TZ 9-bo'lim)

**Fayl:** `templates/base.html`

Navbar linklari `{% comment %}` ichida turibdi (URL'lar tayyor bo'lmaguncha
xato bermasligi uchun). QADAM 4–8 tugagach — **komment belgilarini olib
tashlang** (`{% comment %}` va `{% endcomment %}` qatorlarini o'chiring).

Natija (TZ):
- Login qilmagan: Home, Login, Register
- Login qilgan: Home, Courses, Profile, Logout
- Teacher (ruxsatli): + Create Course — buni `{% if perms.courses.add_course %}` beradi

---

## QADAM 10 — Password reset (TZ 7-bo'lim)

View yozilmaydi — Django'ning tayyor 4 ta view'i ulanadi.

**1) Fayl:** `config/settings.py` — TODO joyiga:

```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

**2) Fayl:** `accounts/urls.py` — 4 ta yo'l:

**NAMUNA:**

```python
path('password-reset/',
     auth_views.PasswordResetView.as_view(
         template_name='accounts/password_reset.html'),
     name='password_reset'),
path('password-reset/done/',
     auth_views.PasswordResetDoneView.as_view(
         template_name='accounts/password_reset_done.html'),
     name='password_reset_done'),
path('reset/<uidb64>/<token>/',
     auth_views.PasswordResetConfirmView.as_view(
         template_name='accounts/password_reset_confirm.html'),
     name='password_reset_confirm'),
path('reset/done/',
     auth_views.PasswordResetCompleteView.as_view(
         template_name='accounts/password_reset_complete.html'),
     name='password_reset_complete'),
```

**3) Shablonlar:** `password_reset.html` va `password_reset_confirm.html`
ichidagi TODO'larga oddiy forma yozing (register/login'dagi kabi):

```html
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button class="btn" type="submit">Yuborish</button>
</form>
```

**Tekshirish:** `/accounts/password-reset/` da email kiritasiz →
**terminalda** tiklash havolasi chiqadi → havola orqali yangi parol
o'rnatasiz → yangi parol bilan kirasiz.

---

## QADAM 11 — Groups va Permissions (TZ 5-bo'lim, kodsiz)

1. `/admin/` ga superuser bilan kiring.
2. **Groups → Add group**: `Students`, `Teachers`, `Admins` yarating.
3. `Teachers` guruhini ochib, permissions ro'yxatidan
   `courses | course | Can add course` ni tanlang → saqlang.
4. **Users** da foydalanuvchini ochib:
   - kerakli guruhga qo'shing (Groups);
   - `role` maydonini mos qiymatga o'rnating.

**Tekshirish (TZ 16 — yakuniy natija):**
- Teacher login qilsa → navbar'da **Create Course** ko'rinadi, kurs qo'sha oladi.
- Student login qilsa → link ko'rinmaydi; `/courses/create/` ga qo'lda kirsa —
  **403 Forbidden** (bu `raise_exception=True` ishi).
- Student `/courses/` da ro'yxatni ko'ra oladi.

---

## Sahifalar xaritasi (TZ 8-bo'lim)

| Sahifa | URL | Kim kiradi |
|---|---|---|
| Home | `/` | Hamma |
| Register | `/accounts/register/` | Login qilmagan |
| Login | `/accounts/login/` | Login qilmagan |
| Logout | `/accounts/logout/` | Login qilgan |
| Profile | `/accounts/profile/` | Login qilgan |
| Course list | `/courses/` | Login qilgan |
| Course create | `/courses/create/` | Teacher / ruxsatli |
| Password reset | `/accounts/password-reset/` | Hamma |

---

## Superuser yaratish

```bash
python manage.py createsuperuser
```

## Test login ma'lumotlari (topshirishdan oldin o'zingiznikini yozing)

| Rol | Email | Parol |
|---|---|---|
| Admin | admin@example.com | ... |
| Teacher | teacher@example.com | ... |
| Student | student@example.com | ... |

---

## Baholash mezoni (TZ 13-bo'lim)

| Talab | Ball |
|---|---|
| Django loyiha to'g'ri yaratilgan | 10 |
| Custom User Model ishlatilgan | 15 |
| Email orqali login ishlaydi | 10 |
| Register, Login, Logout ishlaydi | 15 |
| Profile + @login_required | 10 |
| Groups va Permissions | 10 |
| @permission_required to'g'ri | 10 |
| Password reset ishlaydi | 10 |
| Template va navbar | 5 |
| Kod tartibli | 5 |

## Qo'shimcha (bonus, TZ 12)
Profile update · Password change · Avatar · Teacher o'z kurslarini edit/delete ·
Student kursga yozilishi · Bootstrap dizayn · Custom permission va h.k.

## Xavfsizlik (TZ 10)
Parol faqat xeshlanган holda saqlanadi (`set_password` / `form.save()`).
Barcha POST formalarda `{% csrf_token %}`. `DEBUG=True` faqat development.
`SECRET_KEY` va `db.sqlite3` GitHubga chiqmasin (`.gitignore`da bor).

## Topshirish (TZ 14)
GitHub repository: README.md, requirements.txt, manage.py, app'lar,
templates, static — hammasi shu tuzilmada.
#   s t u d e n t _ p o r t a l  
 #   s t u d e n t _ p o r t a l  
 #   s t u d e n t _ p o r t a l  
 
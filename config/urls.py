"""
Loyiha darajasidagi URL'lar. Bu fayl TAYYOR.
accounts/ va courses/ ichidagi urls.py'larni SIZ to'ldirasiz.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('courses.urls')),
    path('accounts/', include('accounts.urls')),
]
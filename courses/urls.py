"""
courses/urls.py — kurs manzillari (TZ 8-bo'lim).

TODO (QADAM 8): ikkita yo'lni qo'shing (NAMUNA README'da):
  ''         -> views.course_list,   name='course_list'
  'create/'  -> views.course_create, name='course_create'
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='home'),
    path('create/', views.course_create, name='course_create'),

    # TODO (QADAM 8): shu yerga ikkita path qo'shing.
]
"""
courses/views.py — course_list va course_create (TZ 5 va 6-bo'limlar)

TODO (QADAM 8): ikkala view'ni o'zingiz yozing.
NAMUNA: README.md -> "QADAM 8".
"""

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Kerak bo'ladigan importlar:
# from django.contrib.auth.decorators import login_required, permission_required
# from .models import Course


# TODO (QADAM 8a): course_list view'ini yozing.
#   [ ] @login_required qo'ying (faqat login qilganlar ko'radi — TZ 8)
#   [ ] Barcha kurslarni oling (yangi birinchi bo'lsin)
#   [ ] 'courses/course_list.html' ga {'courses': ...} bilan render qiling
def course_list(request):
    return render(request, 'courses/course_list.html', {'courses': []})


# TODO (QADAM 8b): course_create view'ini yozing.
#   [ ] @permission_required('courses.add_course', raise_exception=True) qo'ying
#       (TZ 5-bo'limda aynan shu talab qilingan!)
#   [ ] POST bo'lsa: Course.objects.create(
#           title=..., description=..., created_by=request.user)
#       so'ng redirect('course_list')
#   [ ] GET bo'lsa: 'courses/course_form.html' ni ko'rsating
def course_create(request):
    return render(request, 'courses/course_form.html')



@login_required
def home(request):
    return render(request, 'courses/home.html')

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Course
from .forms import CourseForm

@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})


@login_required
def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.created_by = request.user
            course.save()
            return redirect('home')
    else:
        form = CourseForm()

    return render(request, 'courses/course_form.html', {'form': form})
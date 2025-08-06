# courseapp/views.py

from django.shortcuts import render, get_object_or_404
from .models import Course

def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    lessons = course.lessons.all()
    teachers = course.teachers.all()
    return render(request, 'courseapp/course_detail.html', {
        'course': course,
        'lessons': lessons,
        'teachers': teachers,
    })


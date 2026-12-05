from django.urls import path
from .views import *

urlpatterns = [
    path('student/',show_student,name='show_student'),
    path('teacher/',show_teacher,name='show_teacher'),
    path('course/',show_course,name='show_course'),
    path('teacher_course/',show_teacher_course,name='show_teacher_course'),
    path('grade/',show_grade,name='show_grade')
]

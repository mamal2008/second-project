from django.shortcuts import render
from .models import *
def show_student(request):
    students=Student.objects.all()
    return render(request,'show_student.html',{'st':students})

def show_teacher(request):
    teachers=Teacher.objects.all()
    return render(request,'show_teacher.html',{'ta':teachers})

def show_course(request):
    courses=Course.objects.all()
    return render(request,'show_course.html',{'co':courses})

def show_teacher_course(request):
    teacher_course=TeacherCourse.objects.all()
    return render(request,'show_teacher_course.html',{'tc':teacher_course})

def show_grade(request):
    grades=Grade.objects.all()
    return render(request,'show_grade.html',{'gr':grades})

from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
class Student(models.Model):
    name=models.CharField(max_length=20)
    last_name=models.CharField(max_length=20)
    age=models.DecimalField(max_digits=4,decimal_places=2,validators=[MinValueValidator(0),MaxValueValidator(20)])
    
    def __str__(self):
        return self.name

class Teacher(models.Model):
    name=models.CharField( max_length=50)
    last_name=models.CharField(max_length=20)
    age=models.DecimalField(max_digits=4,decimal_places=2,validators=[MinValueValidator(0),MaxValueValidator(60)])

    def __str__(self):
            return self.name

class Course(models.Model):
    name=models.CharField( max_length=50)
    unit=models.DecimalField(max_digits=2,decimal_places=0,validators=[MinValueValidator(0),MaxValueValidator(6)])

    def __str__(self):
            return self.name

class TeacherCourse(models.Model):
    teacher=models.ForeignKey(Teacher,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    semaster=models.IntegerField()
    class Meta:
        constraints=[
            models.UniqueConstraint(fields=['teacher','course'],name='uniqe')
        ]

    def __str__(self):
            return f'{self.teacher}+{self.course}'

class Grade(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    score=models.IntegerField()

    def __str__(self):
            return f'{self.student}+{self.course}'
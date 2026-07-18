from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class BaseInfo(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Instructor(models.Model):
    name = models.CharField(max_length=100)
    expertise = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Course(BaseInfo):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)

    instructor = models.ForeignKey(Instructor,on_delete=models.SET_NULL,null=True,blank=True)

    def __str__(self):
        return self.title

class Student(models.Model):
    enrolled_date = models.DateTimeField(auto_now_add=True)

    user = models.OneToOneField(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

class Enrollment(models.Model):
    enrolled_on = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)

    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    def __str__(self):
        return self.student.user.username



class Review(BaseInfo):
    rating = models.DecimalField(max_digits=2,decimal_places=1,validators=[
        MinValueValidator(1),
        MaxValueValidator(5)
    ])

    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    student = models.ForeignKey(Student,on_delete=models.CASCADE)

    def __str__(self):
        return self.student.user.username
from django.db import models

# Create your models here.

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    admission_number = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    form = models.CharField(max_length=10, choices=[
        ('Form 1', 'Form 1'),
        ('Form 2', 'Form 2'),
        ('Form 3', 'Form 3'),
        ('Form 4', 'Form 4'),
    ])
# Ongeza hii chini ya class Student
class Teacher(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    employee_number = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=15)
    subject_specialty = models.CharField(max_length=50)
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.admission_number})"
class Subject(models.Model):
    name = models.CharField(max_length=50)  
    code = models.CharField(max_length=10, unique=True)  
    description = models.TextField(blank=True, null=True)  
    def __str__(self):
        return f"{self.name} ({self.code})"
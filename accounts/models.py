from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True, null=True)  # <--- Ongeza hii
    last_name = models.CharField(max_length=50)
    admission_number = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    form = models.CharField(max_length=10, choices=[
        ('Form 1', 'Form 1'),
        ('Form 2', 'Form 2'),
        ('Form 3', 'Form 3'),
        ('Form 4', 'Form 4'),
    ])
    subjects = models.ManyToManyField('Subject', blank=True, related_name='students')
    
    def __str__(self):
        return f"{self.first_name} {self.middle_name or ''} {self.last_name} ({self.admission_number})"

class Subject(models.Model):
    name = models.CharField(max_length=50)  
    code = models.CharField(max_length=10, unique=True)  
    description = models.TextField(blank=True, null=True)  
    is_compulsory = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} ({self.code})"

class Teacher(models.Model):
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True, null=True)  # <--- Ongeza hii
    last_name = models.CharField(max_length=50)
    employee_number = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=15)
    subjects = models.ManyToManyField(Subject, blank=True, related_name='teachers')
    
    def __str__(self):
        return f"{self.first_name} {self.middle_name or ''} {self.last_name}"
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance')
    date = models.DateField()
    is_present = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('student', 'date')
    
    def __str__(self):
        status = "Alikuwepo" if self.is_present else "Hakuwepo"
        return f"{self.student.first_name} - {self.date} ({status})"

# HAPA NDIYO RESULT IPO
class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='results')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='results')
    exam_name = models.CharField(max_length=50)
    marks = models.DecimalField(max_digits=5, decimal_places=2)
    date = models.DateField()
    
    def __str__(self):
        return f"{self.student.first_name} - {self.subject.name} ({self.marks})"
    
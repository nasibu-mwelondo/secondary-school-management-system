from django import forms
from .models import Student, Teacher, Subject, Attendance

# 1. Fomu ya Mwanafunzi
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'admission_number', 'date_of_birth', 'form','subjects']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'admission_number': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'form': forms.Select(attrs={'class': 'form-control'}),
            'subjects': forms.CheckboxSelectMultiple(),
        }

# 2. Fomu ya Mwalimu (Tumia ManyToManyField ya Masomo)
class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'employee_number', 'phone_number', 'subjects']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'employee_number': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
        
            'subjects': forms.CheckboxSelectMultiple(), 
        }

# 3. Fomu ya Somo
class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'code', 'description','is_compulsory']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'code': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_compulsory': forms.CheckboxInput(attrs={'class':'form-check-input'})
        }
        from .models import Student, Teacher, Subject, Attendance

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'date', 'is_present']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'is_present': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
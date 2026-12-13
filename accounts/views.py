from django.shortcuts import render, redirect
from django.db.models import Count, Q
from .models import Student, Teacher, Subject, Attendance, Result
from .forms import StudentForm, TeacherForm, SubjectForm, AttendanceForm, ResultForm

# 1. Dashboard
def dashboard(request):
    idadi_ya_wanafunzi = Student.objects.count() 
    idadi_ya_walimu = Teacher.objects.count()
    idadi_ya_masomo = Subject.objects.count()
    idadi_ya_matokeo = Result.objects.count()
    return render(request, 'accounts/dashboard.html', {
        'idadi_ya_wanafunzi': idadi_ya_wanafunzi,
        'idadi_ya_walimu': idadi_ya_walimu,
        'idadi_ya_masomo': idadi_ya_masomo,
        'idadi_ya_matokeo': idadi_ya_matokeo
    })

# 2. Wanafunzi
def student_list(request):
    wanafunzi = Student.objects.all()
    return render(request, 'accounts/student_list.html', {'wanafunzi': wanafunzi})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
        compulsory_subjects = Subject.objects.filter(is_compulsory=True)
        form.fields['subjects'].initial = compulsory_subjects
    return render(request, 'accounts/add_student.html', {'form': form})

# 3. Walimu
def teacher_list(request):
    walimu = Teacher.objects.all()
    return render(request, 'accounts/teacher_list.html', {'walimu': walimu})

def add_teacher(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm()
    return render(request, 'accounts/add_teacher.html', {'form': form})

# 4. Masomo
def subject_list(request):
    masomo = Subject.objects.all()
    return render(request, 'accounts/subject_list.html', {'masomo': masomo})

def add_subject(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'accounts/add_subject.html', {'form': form})

# 5. Mahudhurio
def attendance_list(request):
    mahudhurio = Attendance.objects.all().order_by('-date')
    return render(request, 'accounts/attendance_list.html', {'mahudhurio': mahudhurio})

def add_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'accounts/add_attendance.html', {'form': form})

def attendance_report(request):
    wanafunzi = Student.objects.annotate(
        total_present=Count('attendance', filter=Q(attendance__is_present=True)),
        total_absent=Count('attendance', filter=Q(attendance__is_present=False)),
        total_days=Count('attendance')
    )
    ripoti = []
    for mwanafunzi in wanafunzi:
        if mwanafunzi.total_days > 0:
            asilimia = (mwanafunzi.total_present / mwanafunzi.total_days) * 100
        else:
            asilimia = 0
        ripoti.append({
            'mwanafunzi': mwanafunzi,
            'total_present': mwanafunzi.total_present,
            'total_absent': mwanafunzi.total_absent,
            'total_days': mwanafunzi.total_days,
            'asilimia': round(asilimia, 1)
        })
    return render(request, 'accounts/attendance_report.html', {'ripoti': ripoti})

# 6. Matokeo (Result)
def result_list(request):
    matokeo = Result.objects.all().order_by('-date')
    return render(request, 'accounts/result_list.html', {'matokeo': matokeo})

def add_result(request):
    if request.method == 'POST':
        form = ResultForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('result_list')
    else:
        form = ResultForm()
    return render(request, 'accounts/add_result.html', {'form': form})

def student_report(request, student_id):
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi).order_by('subject__name')
    
    # Kuhesabu wastani wa alama
    if matokeo:
        jumla = sum([r.marks for r in matokeo])
        wastani = jumla / len(matokeo)
    else:
        wastani = 0
    
    return render(request, 'accounts/student_report.html', {
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'wastani': round(wastani, 2)
    })
def student_report(request, student_id):
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi).order_by('subject__name')
    
    # Kuhesabu wastani wa alama
    if matokeo:
        jumla = sum([r.marks for r in matokeo])
        wastani = jumla / len(matokeo)
    else:
        wastani = 0
    
    return render(request, 'accounts/student_report.html', {
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'wastani': round(wastani, 2)
    })
def student_report(request, student_id):
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi).order_by('subject__name')
    
    # Kuhesabu wastani wa alama
    if matokeo:
        jumla = sum([r.marks for r in matokeo])
        wastani = jumla / len(matokeo)
    else:
        wastani = 0
    
    return render(request, 'accounts/student_report.html', {
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'wastani': round(wastani, 2)
    })
def student_report(request, student_id):
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi).order_by('subject__name')
    
    # Kuhesabu wastani wa alama
    if matokeo:
        jumla = sum([r.marks for r in matokeo])
        wastani = jumla / len(matokeo)
    else:
        wastani = 0
    
    return render(request, 'accounts/student_report.html', {
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'wastani': round(wastani, 2)
    })
def student_report(request, student_id):
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi).order_by('subject__name')
    
    # Kuhesabu wastani wa alama
    if matokeo:
        jumla = sum([r.marks for r in matokeo])
        wastani = jumla / len(matokeo)
    else:
        wastani = 0
    
    return render(request, 'accounts/student_report.html', {
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'wastani': round(wastani, 2)
    })
def student_report(request, student_id):
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi).order_by('subject__name')
    
    # Kuhesabu wastani wa alama
    if matokeo:
        jumla = sum([r.marks for r in matokeo])
        wastani = jumla / len(matokeo)
    else:
        wastani = 0
    
    return render(request, 'accounts/student_report.html', {
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'wastani': round(wastani, 2)
    })
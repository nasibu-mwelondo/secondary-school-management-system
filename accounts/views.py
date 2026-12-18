from django.shortcuts import render, redirect
from django.db.models import Count, Q
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from datetime import date
from .models import Student, Teacher, Subject, Attendance, Result
from .forms import StudentForm, TeacherForm, SubjectForm, AttendanceForm, ResultForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Student, Parent
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Student, Parent

# 1. Dashboard
@login_required
def dashboard(request):
    idadi_ya_wanafunzi = Student.objects.count()
    idadi_ya_walimu = Teacher.objects.count()
    idadi_ya_masomo = Subject.objects.count()
    idadi_ya_matokeo = Result.objects.count()
    leo = date.today()
    mahudhurio_leo = Attendance.objects.filter(date=leo).count()
    return render(request, 'accounts/dashboard.html', {
        'idadi_ya_wanafunzi': idadi_ya_wanafunzi,
        'idadi_ya_walimu': idadi_ya_walimu,
        'idadi_ya_masomo': idadi_ya_masomo,
        'idadi_ya_matokeo': idadi_ya_matokeo,
        'mahudhurio_leo': mahudhurio_leo,
    })

# 2. Wanafunzi
@login_required
def student_list(request):
    wanafunzi = Student.objects.all()
    return render(request, 'accounts/student_list.html', {'wanafunzi': wanafunzi})

@login_required
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            base_username = f"{student.first_name.lower()}.{student.last_name.lower()}"
            username = base_username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f"{base_username}{counter}"
                counter += 1
            user = User.objects.create_user(
                username=username,
                password='chalinze123',
                first_name=student.first_name,
                last_name=student.last_name,
            )
            student.user = user
            student.save()
            form.save_m2m()
            return redirect('student_list')
    else:
        form = StudentForm()
        compulsory_subjects = Subject.objects.filter(is_compulsory=True)
        form.fields['subjects'].initial = compulsory_subjects
    return render(request, 'accounts/add_student.html', {'form': form})
# 3. Walimu
@login_required
def teacher_list(request):
    walimu = Teacher.objects.all()
    return render(request, 'accounts/teacher_list.html', {'walimu': walimu})

@login_required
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
@login_required
def subject_list(request):
    masomo = Subject.objects.all()
    return render(request, 'accounts/subject_list.html', {'masomo': masomo})

@login_required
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
@login_required
def attendance_list(request):
    mahudhurio = Attendance.objects.all().order_by('-date')
    return render(request, 'accounts/attendance_list.html', {'mahudhurio': mahudhurio})

@login_required
def add_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'accounts/add_attendance.html', {'form': form})

@login_required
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

# 6. Matokeo
@login_required
def result_list(request):
    matokeo = Result.objects.all().order_by('-date')
    return render(request, 'accounts/result_list.html', {'matokeo': matokeo})

@login_required
def add_result(request):
    if request.method == 'POST':
        form = ResultForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('result_list')
    else:
        form = ResultForm()
    return render(request, 'accounts/add_result.html', {'form': form})

@login_required
def student_report(request, student_id):
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi).order_by('subject__name')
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

# 7. Login / Logout
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'accounts/login.html', {'error': 'Jina au neno la siri si sahihi'})
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')
def public_home(request):
    return render(request, 'accounts/public_home.html')

# Staff Login (kama ilivyo)
def login_staff(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'accounts/login.html', {'error': 'Jina au neno la siri si sahihi'})
    return render(request, 'accounts/login.html')

# Student Login (kwa jina la kwanza + la mwisho)
def login_student(request):
    if request.method == 'POST':
        first_name = request.POST['first_name'].strip().lower()
        last_name = request.POST['last_name'].strip().lower()
        try:
            student = Student.objects.get(first_name__iexact=first_name, last_name__iexact=last_name)
            request.session['student_id'] = student.id
            return redirect('student_portal')
        except Student.DoesNotExist:
            return render(request, 'accounts/login.html', {'error': 'Mwanafunzi huyu hajapatikana'})
    return render(request, 'accounts/login.html')

# Parent Login (kwa namba ya simu)
def login_parent(request):
    if request.method == 'POST':
        phone_number = request.POST['phone_number'].strip()
        try:
            parent = Parent.objects.get(phone_number=phone_number)
            request.session['parent_id'] = parent.id
            return redirect('parent_portal')
        except Parent.DoesNotExist:
            return render(request, 'accounts/login.html', {'error': 'Namba hii haijasajiliwa kama mzazi'})
    return render(request, 'accounts/login.html')
@login_required
def student_portal(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('login')
    mwanafunzi = Student.objects.get(id=student_id)
    matokeo = Result.objects.filter(student=mwanafunzi)
    mahudhurio = Attendance.objects.filter(student=mwanafunzi)
    return render(request, 'accounts/student_portal.html', {
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'mahudhurio': mahudhurio,
    })

@login_required
def parent_portal(request):
    parent_id = request.session.get('parent_id')
    if not parent_id:
        return redirect('login')
    mzazi = Parent.objects.get(id=parent_id)
    mwanafunzi = mzazi.student
    matokeo = Result.objects.filter(student=mwanafunzi)
    mahudhurio = Attendance.objects.filter(student=mwanafunzi)
    return render(request, 'accounts/parent_portal.html', {
        'mzazi': mzazi,
        'mwanafunzi': mwanafunzi,
        'matokeo': matokeo,
        'mahudhurio': mahudhurio,
    })
@login_required
def change_password(request):
    if request.method == 'POST':
        new_password = request.POST['new_password']
        confirm_password = request.POST['confirm_password']
        
        if new_password != confirm_password:
            return render(request, 'accounts/change_password.html', {'error': 'Neno la siri na uthibitisho havilingani'})
        
        user = request.user
        user.set_password(new_password)
        user.save()
        
        # Weka alama kwamba amebadilisha password
        if hasattr(user, 'student'):
            user.student.is_password_changed = True
            user.student.save()
        
        return redirect('dashboard')
    
    return render(request, 'accounts/change_password.html')

def login_student(request):
    if request.method == 'POST':
        username = request.POST['username'].strip().lower()
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and hasattr(user, 'student'):
            login(request, user)
            if not user.student.is_password_changed:
                return redirect('change_password')
            return redirect('dashboard')
        else:
            return render(request, 'accounts/login.html', {'error': 'Jina au neno la siri si sahihi'})
    return redirect('login')

def login_parent(request):
    if request.method == 'POST':
        phone = request.POST['phone_number'].strip()
        try:
            parent = Parent.objects.get(phone_number=phone)
            request.session['parent_id'] = parent.id
            return redirect('parent_portal')
        except Parent.DoesNotExist:
            return render(request, 'accounts/login.html', {'error': 'Namba hii haijasajiliwa kama mzazi'})
    return redirect('login')
from django.urls import path
from . import views

urlpatterns = [
    path('', views.public_home, name='public_home'),
    path('', views.dashboard, name='dashboard'),
    path('wanafunzi/', views.student_list, name='student_list'),
    path('wanafunzi/ongeza/', views.add_student, name='add_student'),
    path('walimu/', views.teacher_list, name='teacher_list'),
    path('walimu/ongeza/', views.add_teacher, name='add_teacher'),
    path('masomo/', views.subject_list, name='subject_list'),
    path('masomo/ongeza/', views.add_subject, name='add_subject'),
    path('mahudhurio/', views.attendance_list, name='attendance_list'),
    path('mahudhurio/ongeza/', views.add_attendance, name='add_attendance'),
    path('mahudhurio/ripoti/', views.attendance_report, name='attendance_report'),
    path('matokeo/', views.result_list, name='result_list'),
    path('matokeo/ongeza/', views.add_result, name='add_result'),
    path('wanafunzi/ripoti/<int:student_id>/', views.student_report, name='student_report'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('login/staff/', views.login_staff, name='login_staff'),
    path('login/student/', views.login_student, name='login_student'),  
    path('login/parent/', views.login_parent, name='login_parent'),
    path('student-portal/', views.student_portal, name='student_portal'),
    path('parent-portal/', views.parent_portal, name='parent_portal'),
    path('badilisha-password/', views.change_password, name='change_password'),
    path('login/student/', views.login_student, name='login_student'),
    path('login/parent/', views.login_parent, name='login_parent'),
]
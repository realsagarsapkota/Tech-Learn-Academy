from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("academy/courses/", views.courses_list, name="courses_list"),
    path("academy/trainers/", views.trainers_list, name="trainers_list"),
    path("academy/students/", views.students_list, name="students_list"),
    # To view course, student and trainer
    path("academy/courses/<int:id>/", views.course_detail, name="course_detail"),    
    path("academy/students/<int:id>/", views.student_detail, name="student_detail"),    
    path("academy/trainers/<int:id>/", views.trainer_detail, name="trainer_detail"),
    # To add course, student and trainer
     path("academy/courses/add-course/", views.add_course, name="add_course"),
     path("academy/students/add-student/", views.add_student, name="add_student"),
     path("academy/trainers/add-trainer/", views.add_trainer, name="add_trainer"),
    # To edit course, student and trainer
    path('academy/courses/edit/<int:id>/', views.edit_course, name='edit_course'),
    path('academy/students/edit/<int:id>/', views.edit_student, name='edit_student'),  
    path('academy/trainers/edit/<int:id>/', views.edit_trainer, name='edit_trainer'),
    # To delete course, student and trainer
    path('academy/courses/delete/<int:id>/', views.delete_course, name='delete_course'),
    path('academy/students/delete/<int:id>/', views.delete_student, name='delete_student'),  
    path('academy/trainers/delete/<int:id>/', views.delete_trainer, name='delete_trainer'),  
]

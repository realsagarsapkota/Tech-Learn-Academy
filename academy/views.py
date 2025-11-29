from django.shortcuts import render
from .models import Course, Trainer, Student
from django.shortcuts import render, get_object_or_404, redirect
from .forms import CourseForm, StudentForm, TrainerForm
from django.contrib.auth.decorators import login_required, permission_required

# Create your views here.


def home(request):

    # # To display all records from the each model
    courses = Course.objects.all()
    trainers = Trainer.objects.all()
    students = Student.objects.all()

    # To count records from the each model
    total_courses = Course.objects.count()
    total_trainers = Trainer.objects.count()
    total_students = Student.objects.count()

    context = {
        "total_courses": total_courses,
        "total_trainers": total_trainers,
        "total_students": total_students,
        "courses": courses,
        "trainers": trainers,
        "students": students,
    }
    print("Home view loaded")
    return render(request, "academy/homepage.html", context)

@login_required
def courses_list(request):
    courses = Course.objects.all()
    return render(request, "academy/course_list.html", {"courses": courses})

@login_required
def trainers_list(request):
    trainers = Trainer.objects.all()
    return render(request, "academy/trainer_list.html", {"trainers": trainers})

@login_required
def students_list(request):
    students = Student.objects.all()
    return render(request, "academy/student_list.html", {"students": students})


# view for course detail
@login_required
def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, "academy/course_detail.html", {"course": course})


# view for student detail view
@login_required
@permission_required("academy.view_student", raise_exception=True)
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    context = {
        "student": student,
    }
    return render(request, "academy/student_detail.html", context)


# view for trainer detail page
@login_required
@permission_required("academy.view_trainer", raise_exception=True)
def trainer_detail(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    context = {
        "trainer": trainer,
    }
    return render(request, "academy/trainer_detail.html", context)


# view to add course
@login_required
@permission_required("academy.add_course", raise_exception=True)
def add_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('courses_list')
    else:
        form = CourseForm()
    return render(request, "academy/add_course.html", {"form": form})


# view to add students
@login_required
@permission_required("academy.add_student", raise_exception=True)
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students_list')
    else:
        form = StudentForm()
    return render(request, "academy/add_student.html", {"form": form})


# view to add trainers
@login_required
@permission_required("academy.add_trainer", raise_exception=True)
def add_trainer(request):
    if request.method == "POST":
        form = TrainerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('trainers_list')
    else:
        form = TrainerForm()
    return render(request, "academy/add_trainer.html", {"form": form})


# view to edit course
@login_required
@permission_required("academy.change_course", raise_exception=True)
def edit_course(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('courses_list')
    else:
        form = CourseForm(instance=course)
    return render(request, "academy/edit_course.html", {"form": form})


# view to edit student
@login_required
@permission_required("academy.change_student", raise_exception=True)
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('students_list')
    else:
        form = StudentForm(instance=student)
    return render(request, "academy/edit_student.html", {"form": form})


# view to edit trainer
@login_required
@permission_required("academy.change_trainer", raise_exception=True)
def edit_trainer(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    if request.method == "POST":
        form = TrainerForm(request.POST, instance=trainer)
        if form.is_valid():
            form.save()
            return redirect('trainers_list')
    else:
        form = TrainerForm(instance=trainer)
    return render(request, "academy/edit_trainer.html", {"form": form})


# view to delete course
@login_required
@permission_required("academy.delete_course", raise_exception=True)
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == "POST":
        course.delete()
        return redirect('courses_list')
    return render(request, "academy/delete_course.html", {"course": course})


# view to delete student
@login_required
@permission_required("academy.delete_student", raise_exception=True)
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        return redirect('students_list')
    return render(request, "academy/delete_student.html", {"student": student})


# view to delete trainer
@login_required
@permission_required("academy.delete_trainer", raise_exception=True)
def delete_trainer(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    if request.method == "POST":
        trainer.delete()
        return redirect('trainers_list')
    return render(request, "academy/delete_trainer.html", {"trainer": trainer})
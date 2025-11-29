from django import forms
from .models import Course, Student, Trainer

# Form to add course
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course_name', 'description', 'duration', 'course_image']

# Form to edit and dlt student
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"

# Form to edit and dlt trainer
class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = "__all__"
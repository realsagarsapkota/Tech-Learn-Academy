from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Course(models.Model):
    course_name = models.CharField(max_length=50)
    description = models.TextField()
    duration = models.PositiveIntegerField(default=1, help_text="Duration in weeks")
    course_image = models.ImageField(
        upload_to="media/courses_images", blank=True, null=True
    )

    def __str__(self):
        return f"{self.course_name}"


class Trainer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=25)
    last_name = models.CharField(max_length=25)
    email = models.EmailField(unique=True)
    expertise = models.CharField(max_length=25)
    trainer_photo = models.ImageField(
        upload_to="media/trainers_images", blank=True, null=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=25)
    last_name = models.CharField(max_length=25)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=False)
    enrolled_course = models.ForeignKey(
        Course, on_delete=models.SET_NULL, blank=True, null=True
    )
    trainer = models.ForeignKey(
        Trainer, on_delete=models.SET_NULL, blank=True, null=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

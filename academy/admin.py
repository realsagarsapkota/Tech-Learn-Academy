from django.contrib import admin
from .models import Course, Trainer, Student


# Register your models here.
class CourseAdmin(admin.ModelAdmin):
    list_display = ["id", "course_name", "duration", "description", "course_image"]
    list_filter = ["course_name"]
    search_fields = ["course_name", "duration"]
    # list_display_links = ("name",)
    ordering = ["id"]


class TrainerAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "full_name",
        "email",
        "expertise",
        "trainer_photo",
    ]
    search_fields = ["email", "expertise"]
    list_filter = ["email", "expertise"]
    ordering = ["id"]


class StudentAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "full_name",
        "email",
        "is_active",
        "enrolled_course",
        "trainer",
    ]
    search_fields = ["email", "enrolled_course", "trainer"]
    list_filter = ["enrolled_course", "trainer"]
    ordering = ["id"]


admin.site.register(Course, CourseAdmin)
admin.site.register(Trainer, TrainerAdmin)
admin.site.register(Student, StudentAdmin)

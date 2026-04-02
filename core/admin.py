from django.contrib import admin
from .models import School, Grade, Stream, Subject, Teacher, Student

@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'registration_number', 'phone', 'email']
    search_fields = ['name', 'registration_number']

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(Stream)
class StreamAdmin(admin.ModelAdmin):
    list_display = ['name', 'grade']
    list_filter = ['grade']
    search_fields = ['name']

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'subject_type']
    list_filter = ['subject_type', 'grades']
    search_fields = ['name', 'code']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['teacher_id', 'full_name', 'email', 'phone', 'employment_type', 'is_active']
    list_filter = ['employment_type', 'is_active']
    search_fields = ['teacher_id', 'first_name', 'last_name', 'email']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['admission_number', 'full_name', 'grade', 'stream', 'gender', 'is_active']
    list_filter = ['grade', 'stream', 'gender', 'is_active']
    search_fields = ['admission_number', 'first_name', 'last_name', 'parent_phone']
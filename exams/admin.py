from django.contrib import admin
from .models import Exam, ExamResult

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['name', 'term', 'academic_year', 'start_date', 'end_date']
    list_filter = ['term', 'academic_year']

@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'exam', 'marks_obtained', 'grade', 'points']
    list_filter = ['exam', 'subject', 'grade']
    search_fields = ['student__first_name', 'student__last_name']

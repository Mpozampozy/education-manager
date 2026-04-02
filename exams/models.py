from django.db import models
from core.models import Student, Subject
from django.core.validators import MinValueValidator, MaxValueValidator

class Exam(models.Model):
    TERM_CHOICES = [
        ('term1', 'Term 1'),
        ('term2', 'Term 2'),
        ('term3', 'Term 3'),
    ]
    
    name = models.CharField(max_length=100)
    term = models.CharField(max_length=10, choices=TERM_CHOICES)
    academic_year = models.CharField(max_length=9)
    start_date = models.DateField()
    end_date = models.DateField()
    
    def __str__(self):
        return f"{self.name} - {self.academic_year}"

class ExamResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0), MaxValueValidator(100)])
    grade = models.CharField(max_length=2, blank=True)
    points = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    
    def save(self, *args, **kwargs):
        # Kenyan CBC Grading System
        marks = float(self.marks_obtained)
        if marks >= 80:
            self.grade = 'A'
            self.points = 12
        elif marks >= 75:
            self.grade = 'A-'
            self.points = 11
        elif marks >= 70:
            self.grade = 'B+'
            self.points = 10
        elif marks >= 65:
            self.grade = 'B'
            self.points = 9
        elif marks >= 60:
            self.grade = 'B-'
            self.points = 8
        elif marks >= 55:
            self.grade = 'C+'
            self.points = 7
        elif marks >= 50:
            self.grade = 'C'
            self.points = 6
        elif marks >= 45:
            self.grade = 'C-'
            self.points = 5
        elif marks >= 40:
            self.grade = 'D+'
            self.points = 4
        elif marks >= 35:
            self.grade = 'D'
            self.points = 3
        elif marks >= 30:
            self.grade = 'D-'
            self.points = 2
        else:
            self.grade = 'E'
            self.points = 1
        super().save(*args, **kwargs)
    
    class Meta:
        unique_together = ['student', 'subject', 'exam']
    
    def __str__(self):
        return f"{self.student.full_name} - {self.subject.name}: {self.marks_obtained} ({self.grade})"
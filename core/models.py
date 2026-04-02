from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class School(models.Model):
    name = models.CharField(max_length=200)
    registration_number = models.CharField(max_length=50, unique=True)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    motto = models.CharField(max_length=200, blank=True)
    logo = models.ImageField(upload_to='school_logos/', blank=True, null=True)
    
    def __str__(self):
        return self.name

class Grade(models.Model):
    """CBC Grade (Grade 7, 8, 9 for Junior School, 10-12 for Senior School)"""
    GRADES = [
        ('7', 'Grade 7'), ('8', 'Grade 8'), ('9', 'Grade 9'),
        ('10', 'Grade 10'), ('11', 'Grade 11'), ('12', 'Grade 12')
    ]
    name = models.CharField(max_length=10, choices=GRADES, unique=True)
    
    def __str__(self):
        return self.get_name_display()

class Stream(models.Model):
    name = models.CharField(max_length=20)  # e.g., "East", "West", "North"
    grade = models.ForeignKey(Grade, on_delete=models.CASCADE, related_name='streams')
    
    class Meta:
        unique_together = ['name', 'grade']
    
    def __str__(self):
        return f"{self.grade} - {self.name}"

class Subject(models.Model):
    SUBJECT_TYPES = [
        ('core', 'Core Subject'),
        ('elective', 'Elective'),
        ('optional', 'Optional'),
    ]
    
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    subject_type = models.CharField(max_length=20, choices=SUBJECT_TYPES)
    grades = models.ManyToManyField(Grade, related_name='subjects')
    
    def __str__(self):
        return f"{self.name} ({self.code})"

class Teacher(models.Model):
    EMPLOYMENT_TYPES = [
        ('permanent', 'Permanent'),
        ('contract', 'Contract'),
        ('part_time', 'Part Time'),
    ]
    
    teacher_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    subjects = models.ManyToManyField(Subject, related_name='teachers')
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_TYPES)
    qualification = models.CharField(max_length=200)
    join_date = models.DateField()
    is_active = models.BooleanField(default=True)
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def __str__(self):
        return self.full_name

class Student(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female')]
    
    admission_number = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    stream = models.ForeignKey(Stream, on_delete=models.CASCADE)
    parent_name = models.CharField(max_length=200)
    parent_phone = models.CharField(max_length=15)
    parent_email = models.EmailField(blank=True)
    address = models.TextField()
    enrollment_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def __str__(self):
        return f"{self.admission_number} - {self.full_name}"
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Exam, ExamResult
from core.models import Student

@login_required
def exam_list(request):
    exams = Exam.objects.all().order_by('-academic_year', '-start_date')
    return render(request, 'exams/exam_list.html', {'exams': exams})

@login_required
def exam_results(request, exam_id):
    exam = Exam.objects.get(id=exam_id)
    
    # Try to get student if logged in user is a student
    try:
        student = Student.objects.get(user=request.user)
        results = ExamResult.objects.filter(student=student, exam=exam)
        total_points = sum(r.points for r in results)
        average = results.aggregate(models.Avg('marks_obtained'))['marks_obtained__avg']
        return render(request, 'exams/student_results.html', {
            'exam': exam,
            'results': results,
            'total_points': total_points,
            'average': average,
            'student': student
        })
    except Student.DoesNotExist:
        # For teachers/admins, show all results
        return render(request, 'exams/exam_results.html', {'exam': exam})
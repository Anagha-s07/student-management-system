from django.shortcuts import render, redirect
from .models import Student
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

@login_required
def student_list(request):
    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    return render(
        request,
        'students/student_list.html',
        {'students': students}
    )

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        course = request.POST['course']
        semester = request.POST['semester']

        Student.objects.create(
            name=name,
            email=email,
            course=course,
            semester=semester
        )

        return redirect('student_list')

    return render(request, 'students/add_student.html')

def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.semester = request.POST['semester']
        student.save()

        return redirect('student_list')

    return render(request, 'students/edit_student.html', {'student': student})

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('student_list')

    return render(request, 'students/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')
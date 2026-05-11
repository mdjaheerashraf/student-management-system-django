from django.shortcuts import render, redirect
from .models import Student

# Create your views here.
def home(request):
    students = Student.objects.all()
    return render(request,'home.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        email = request.POST['email']

        Student.objects.create(
            name=name,
            age=age,
            course=course,
            email=email
        )

        return redirect('home')
    return render(request,'add_student.html')

def update_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.email = request.POST['email']

        student.save()

        return redirect('home')
    return render(request,'update_student.html',{'student':student})

def delete_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student = Student.objects.get(id=id)

        if request.method == 'POST':
            student.delete()
            return redirect('home')
        return render(request,'delete_student.html', {'student':student})


    
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# Read
def student_list(request):
    students = Student.objects.all()
    return render(request,'student_list.html',{'students':students})

# Create
def add_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request,'student_form.html',{'form':form})

# Update
def update_student(request,id):
    student = Student.objects.get(id=id)
    form = StudentForm(request.POST or None,instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request,'student_form.html',{'form':form})

# Delete
def delete_student(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')
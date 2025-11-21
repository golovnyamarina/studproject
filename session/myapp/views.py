from django.shortcuts import render
from .models import *
from django.http import HttpResponseRedirect, HttpResponseNotFound


def index(request):
    student = Students.objects.all()
    session = Sessions.objects.all()
    return render(request, "index.html", {"student": student, "session": session})


def create(request):

    # если запрос POST, сохраняем данные
    if request.method == "POST":
        students = Students()
        students.surname = request.POST.get("surname")
        students.name = request.POST.get("name")
        students.patronymic = request.POST.get("patronymic")
        students.gender = request.POST.get("gender")
        students.date_of_birth = request.POST.get("date_of_birth")
        students.group = request.POST.get("group")
        students.autobiography = request.POST.get("autobiography")
        students.save()
        return HttpResponseRedirect("/")
    # передаем данные в шаблон
    students = Students.objects.all()
    return render(request, "create.html", {"students": students})

def edit(request, id):
        students = Students.objects.get(id=id)
 
        if request.method == "POST":
            students.surname = request.POST.get("surname")
            students.name = request.POST.get("name")
            students.patronymic = request.POST.get("patronymic")
            students.gender = request.POST.get("gender")
            students.date_of_birth = request.POST.get("date_of_birth")
            students.group = request.POST.get("group")
            students.autobiography = request.POST.get("autobiography")
            students.save()
            return HttpResponseRedirect("/")
        else:
            return render(request, "edit.html", {"students": students})
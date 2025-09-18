from django.shortcuts import render,redirect
from django.views import View
from .models import student
from .form import AddStudentForm
from django.utils.decorators import method_decorator
from django.views import View
from .decorator import *



@method_decorator(token_required, name='dispatch')
class Home(View):
    def get(self,request):
        stu_data=student.objects.all()
        return render(request,'core/home.html',{'studata':stu_data})



class AddStudent(View):
    def get(self,request):
        fm=AddStudentForm()
        return render(request,'core/add-student.html',{'form':fm})

    def post(self,request):
        fm=AddStudentForm(request.POST)
        if fm.is_valid():
            fm.save()
            return redirect('/')
        else:
            return render(request,'core/add-student.html',{'form':fm})
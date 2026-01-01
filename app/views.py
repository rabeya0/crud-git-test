from django.shortcuts import render,redirect
from app.models import *

def studentlistpage(r):
    std=studentmodel.objects.all()
    context={
        'data':std
    }
    return render(r,'studentlistpage.html',context)

def addstudent(r):
    if r.method=='POST':
        studentname=r.POST.get('studentname')
        city=r.POST.get('city')
        department=r.POST.get('department')
        age=r.POST.get('age')
        email=r.POST.get('email')
        dob=r.POST.get('dob')
      
        studentmodel(
           studentname=studentname, 
           city=city,
           department=department,
           age=age,
           email=email,
           dob=dob
        ).save()
        print(studentname,city,department,age,email,dob)
        return redirect('studentlistpage')
    
    return render(r,'addstudent.html')



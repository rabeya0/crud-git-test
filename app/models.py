from django.db import models
from app.models import *

class studentmodel(models.Model):
    studentname=models.CharField(max_length=50,null=True)
    city=models.CharField(max_length=50,null=True)
    department=models.CharField(max_length=50,null=True)
    age=models.IntegerField(null=True)
    email=models.EmailField(max_length=254,null=True)
    dob=models.DateField(null=True)



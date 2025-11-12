from django.db import models
from hr.models import JobPost , CandidateApplications
from django.contrib.auth.models import User
# Create your models here.


class MyApplyJobList(models.Model):
    user = models.OneToOneField(to=User,on_delete=models.CASCADE)
    job = models.ForeignKey(to=CandidateApplications,on_delete=models.CASCADE)
    dateYouApply = models.DateTimeField(auto_now_add=True)


class QuestionansList(models.Model):
    Name = models.CharField(max_length=200)
    lastname = models.CharField(max_length=200)
    Question = models.CharField(max_length=200)
    Answer= models.CharField(max_length=400,null=True)
    QDescription= models.CharField(max_length=400)
    




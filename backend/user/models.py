from django.db import models
from django.contrib.postgres.fields import ArrayField
# Create your models here.
class usermodel(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField( max_length=50)
    savedstocks=ArrayField(models.CharField( max_length=250),default=list,blank=True)
from django.db import models

# Create your models here.

class Employee(models.Model):
    firstName  = models.CharField(max_length=30)
    lastName = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='images')
    designation = models.CharField(max_length=200)
    email = models.EmailField(max_length=100, unique=True)
    phoneNo = models.CharField(max_length=12,blank=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.firstName
    


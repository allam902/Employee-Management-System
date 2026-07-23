from django.db import models

class Employee(models.Model):
    emp_id = models.IntegerField()
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.IntegerField()
    department = models.CharField(max_length=50)
    designation = models.CharField(max_length=50)
    salary = models.IntegerField()
    date_of_joining = models.DateField()
    address = models.CharField(max_length=100)
    profilephoto = models.ImageField(upload_to='employees/', blank=True, null=True)

    
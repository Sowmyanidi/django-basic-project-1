from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name = models.CharField(max_length = 100)
    last_name = models.CharField(max_length = 100)
    photo = models.ImageField(upload_to = 'images') #to use "ImgaeField" type field, install "pillow" package (pip install pillow)
    designation = models.CharField(max_length = 100)
    email_address = models.EmailField(max_length = 100, unique = True)
    phone_number = models.CharField(max_length = 10, blank = True) #this field is optional because blank = True
    created_at = models.DateTimeField(auto_now_add = True) #auto_now_add is for one time update.
    updated_at = models.DateTimeField(auto_now=True) #auto_now when the instance is updated.

    def __str__(self):
        return self.first_name


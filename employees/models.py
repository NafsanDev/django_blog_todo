from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    designation = models.CharField(max_length=80)
    phone_number = models.CharField(max_length=12, blank=True)
    email_address = models.EmailField(max_length=80, unique=True)
    photo = models.ImageField(upload_to='images')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.first_name

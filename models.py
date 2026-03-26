from django.db import models

class Register(models.Model):
    mail = models.EmailField()
    address = models.TextField()
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="pending")
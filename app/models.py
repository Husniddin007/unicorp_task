from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = (
        ('user','User'),
        ('owner','Owner')
    )
    role = models.CharField(max_length=10,choices=ROLE_CHOICES, default='user')

    def is_owner(self):
        return self.role == 'owner'
    
class Stadium(models.Model):
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name='stadiums')
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=200,blank=True)
    description = models.TextField(blank=True)
    capacity = models.PositiveIntegerField(null=True,blank=True)

    def __str__(self):
        return self.name
    
class Booking(models.Model):
    stadium = models.ForeignKey(Stadium,on_delete=models.CASCADE,related_name='bookings')
    user = models.ForeignKey(User,models.CASCADE,related_name='bookings')
    start = models.DateTimeField()
    end = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    note = models.TextField(blank=True)

    class Meta:
        ordering = ['-start']

    def __str__(self):
        return f"{self.stadium.name} | {self.user.username} | {self.start} - {self.end}"

    
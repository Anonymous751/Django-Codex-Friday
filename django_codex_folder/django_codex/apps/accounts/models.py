from django.db import models

# Create your models here.
# Registration model 
from django.contrib.auth.models import User

class Profile(models.Model):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    )
    HOBBIES_CHOICES = (
        ('coding', 'Coding'),
        ('reading', 'Reading'),
        ('gaming', 'Gaming'),
        ('music', 'Music'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.PositiveIntegerField(null=True, blank=True)
    city = models.CharField(max_length=50, blank=True)
    state = models.CharField(max_length=50, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    hobbies = models.CharField(max_length=200, blank=True)  # store as comma-separated
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.user.username
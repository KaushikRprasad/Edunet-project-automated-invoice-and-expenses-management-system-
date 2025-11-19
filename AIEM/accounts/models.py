from django.db import models
from django.contrib.auth.models import User

def user_directory_path(instance, filename):
    return f"profile_pics/user_{instance.user.id}/{filename}"

class Profile(models.Model):
    USER_TYPES = (
        ('admin', 'Admin'),
        ('user', 'User'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20, choices=USER_TYPES)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_pic = models.ImageField(upload_to="profiles/", blank=True, null=True)


    first_login = models.BooleanField(default=True)
    
    def __str__(self):
        return self.user.username


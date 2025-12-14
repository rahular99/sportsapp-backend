from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, null=True)
    age = models.PositiveIntegerField(blank=True,null=True)
    profile_picture = models.ImageField(upload_to='profilespictures/', blank=True)
    address = models.TextField(blank=True, null=True)
    role = models.CharField(
        max_length= 20,
        choices={
            ("player","Player"),
            ("organizer","Organizer"),
            ("admin","Admin")
        },
        default="player"
    )


    def __str__(self):
        return self.username
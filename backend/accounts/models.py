from django.db import models
from django.contrib.auth.models import AbstractUser;


# Create your models here.
class Role(models.TextChoices):
    ADMIN = 'admin', 'Admin'
    INSTRUCTOR = 'instructor', 'Instructor'
    STUDENT = 'student', 'Student'

class CustomUser(AbstractUser):
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT
    )

@property
def is_instructor(self):
    return self.role == Role.INSTRUCTOR

@property
def is_student(self):
    return self.role == Role.STUDENT
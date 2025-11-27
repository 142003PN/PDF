from django.db import models

# Create your models here.
class registration(models.Model):
    student_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    courses = models.CharField(max_length=100)
    semester = models.CharField(max_length=20)

    def __str__(self):
        return self.name
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    course = models.CharField(max_length=50)
    semester = models.IntegerField()

    def __str__(self):
        return self.name

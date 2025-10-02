"""this is not default to project app names and ususallu best practice to use startapp model 
from my experience with the django book
"""
from django.db import models

class Drink(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=500)

    def __str__(self):
        return f"{self.name} {self.description}"
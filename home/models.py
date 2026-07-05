from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=400)
    age = models.PositiveSmallIntegerField()
    Class = models.CharField()
    roll = models.IntegerField()
    
    def __str__(self):
        return self.name + ""+self.Class_




# Create your models here.

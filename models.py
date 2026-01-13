from django.db import models

# Create your models here.


class employee (models.Model):
    name = models.CharField(max_length=100)
    nationality = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    status      = models.BooleanField(default=True)
    age         = models.IntegerField( null=True)
    sport       = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

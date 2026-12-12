from django.test import models

class Member(models.model):
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)
    
def __str__(seld):
    return f"{self.firstname} {self.lastname}"

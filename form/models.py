from django.db import models
from django.core.validators import validate_email
class Staff(models.Model):
     name = models.CharField(max_length=14)
     email = models.CharField(max_length=30 , validators= [validate_email])
     
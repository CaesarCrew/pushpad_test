from django.db import models

# Create your models here.

class Noticias(models.Model):
  titulo = models.CharField(max_length=50)
  texto = models.CharField(max_length=4000)
  data = models.DateField()

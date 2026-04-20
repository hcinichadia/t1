from django.db import models
from nomenclature.models import ModelBase
# Create your models here.

     
class Demandeur(models.Model):
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    date_naissance = models.DateField()   
    cin = models.CharField(max_length=20)
    adress = models.CharField(max_length=255)
    mobile = models.CharField(max_length=20)
    mobileParent = models.CharField(max_length=200)
class Offre(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    salaire = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
from django.db import models


class ModelBase(models.Model):
    code = models.CharField(max_length=100, unique=True)
    lb_ar = models.CharField(max_length=200)
    lb_fr = models.CharField(max_length=200)
    lb_an = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.lb_fr or ''}"

    class Meta:
        abstract = True
        ordering = ['code']


class Secteur(ModelBase):
    pass


class Diplome(ModelBase):
    poids = models.PositiveIntegerField()


class SousSecteur(ModelBase):
    secteur = models.ForeignKey(
        Secteur,
        on_delete=models.CASCADE,
        related_name='sous_secteurs'
    )
    updated_at = models.DateTimeField(auto_now=True)


class Specialite(ModelBase):
    sous_secteur = models.ForeignKey(
        SousSecteur,
        on_delete=models.CASCADE,
        related_name='specialites'
    )
    diplome = models.ForeignKey(
        Diplome,
        on_delete=models.CASCADE,
        related_name='specialites'
    )
    updated_at = models.DateTimeField(auto_now=True)
from django import forms
from .models import Secteur, Diplome, SousSecteur


class SecteurForm(forms.ModelForm):
    class Meta:
        model = Secteur
        fields = ['code', 'lb_ar', 'lb_fr', 'lb_an']


class DiplomeForm(forms.ModelForm):
    class Meta:
        model = Diplome
        fields = ['code', 'lb_ar', 'lb_fr', 'lb_an', 'poids']


class SousSecteurForm(forms.ModelForm):
    class Meta:
        model = SousSecteur
        fields = ['code', 'lb_ar', 'lb_fr', 'lb_an', 'secteur']
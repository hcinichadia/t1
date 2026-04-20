from django import forms
from .models import Offre, Demandeur


class OffreForm(forms.ModelForm):
    class Meta:
        model = Offre
        fields = '__all__'


class DemandeurForm(forms.ModelForm):
    class Meta:
        model = Demandeur
        fields = '__all__'
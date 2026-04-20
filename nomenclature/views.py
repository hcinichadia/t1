from django.shortcuts import render, redirect
from rest_framework import viewsets

from .forms import SecteurForm, DiplomeForm, SousSecteurForm
from .models import Secteur
from .serializers import SecteurSerializer


# CREATE SECTEUR
def secteur_create(request):
    if request.method == "POST":
        form = SecteurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('secteur_create')
    else:
        form = SecteurForm()

    return render(request, 'Creation/Secteur.html', {'formSecteur': form})


# LIST SECTEUR
def secteur_list(request):
    secteurs = Secteur.objects.all()
    return render(request, 'Reading/Secteur.html', {'secteur': secteurs})


# CREATE DIPLOME
def diplome_create(request):
    if request.method == 'POST':
        form = DiplomeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('diplome_create')
    else:
        form = DiplomeForm()

    return render(request, 'creation/Diplome.html', {'diplomeform': form})


# CREATE SOUS SECTEUR
def sousSecteur_create(request):
    if request.method == 'POST':
        form = SousSecteurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('sousSecteur_create')
    else:
        form = SousSecteurForm()

    return render(request, 'creation/sous_secteur.html', {'SousSecteurForm': form})


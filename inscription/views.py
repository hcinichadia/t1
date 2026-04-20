from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import generics
from .models import Offre, Demandeur
from .forms import OffreForm, DemandeurForm
from .serializers import DemandeurSerializer


# OFFRE
def offres_list(request):
    offres = Offre.objects.all()
    return render(request, 'demandeur/list.html', {'offres': offres})


def offre_create(request):
    form = OffreForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('offre_list')
    return render(request, 'offre/form.html', {'form': form})


def offre_update(request, id):
    offre = get_object_or_404(Offre, id=id)
    form = OffreForm(request.POST or None, instance=offre)
    if form.is_valid():
        form.save()
        return redirect('offre_list')
    return render(request, 'offre/form.html', {'form': form})


def offre_delete(request, id):
    offre = get_object_or_404(Offre, id=id)
    if request.method == "POST":
        offre.delete()
        return redirect('offre_list')
    return render(request, 'offre/delete.html', {'offre': offre})


# DEMANDEUR
def demandeur_list(request):
    demandeurs = Demandeur.objects.all()
    return render(request, 'demandeur/list.html', {'demandeurs': demandeurs})


def demandeur_create(request):
    form = DemandeurForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('demandeur_list')
    return render(request, 'demandeur/form.html', {'form': form})

class ApiDemandeur(generics.CreateAPIView):
    q=Demandeur.objects.all()
    serializer_class=DemandeurSerializer
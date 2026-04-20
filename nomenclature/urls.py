from django.urls import path
from . import views
from .views import secteur_create , diplome_create , sousSecteur_create , secteur_list

urlpatterns = [
     path('CreateSecteur/', views.secteur_create, name='secteur_create'),
     path('Creatediplome/', views.diplome_create, name='diplome_create'),

     path('listeSecteur',views.sousSecteur_create, name='sousSecteur_create'),
     path('listSecteur/', views.secteur_list, name='secteur_list'),
]
from django.urls import path
from . import views

urlpatterns = [
    # OFFRE
    path('offres/', views.offres_list, name='offres_list'),
    path('offres/create/', views.offre_create, name='offre_create'),
    path('offres/edit/<int:id>/', views.offre_update, name='offre_update'),
    path('offres/delete/<int:id>/', views.offre_delete, name='offre_delete'),

    # DEMANDEUR
    path('demandeurs/', views.demandeur_list, name='demandeur_list'),
    path('demandeurs/add/', views.demandeur_create, name='demandeur_create'),
]
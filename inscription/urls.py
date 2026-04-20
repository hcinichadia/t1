from django.urls import path
from .views import ApiDemandeur

urlpatterns = [
path('api/',ApiDemandeur.as_view(),name='demandeur')
]

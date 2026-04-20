from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from django.http import HttpResponse



urlpatterns = [

    path('admin/', admin.site.urls),
    path('nomenclature/', include('nomenclature.urls')),
    path('inscription/', include('inscription.urls')),
    
]

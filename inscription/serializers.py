from rest_framework import serializers
from .models import Demandeur

class DemandeurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Demandeur
        fields = '__all__'
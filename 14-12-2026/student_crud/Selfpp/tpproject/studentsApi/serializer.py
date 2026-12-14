from rest_framework import serializers
from .models import tpEntity

class TpEntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = tpEntity
        fields = '__all__'
        
from rest_framework import serializers
from .models import usermodel
class userSerializer(serializers.ModelSerializer):
    class Meta:
        model=usermodel
        fields="__all__"
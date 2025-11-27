from rest_framework import serializers
from .models import fruits,Register,Contact

# convert our data into json

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model=fruits
        fields='__all__'

class RegSerializer(serializers.ModelSerializer):
    class Meta:
        model=Register
        fields = ['id', 'name', 'phone_number', 'email']

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model=Contact
        fields='__all__' 
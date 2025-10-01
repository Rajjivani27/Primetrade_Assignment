from rest_framework import serializers
from .models import *
from django.db import transaction

class CustomUserSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True,style={'input_type':'password'})
    class Meta:
        model = CustomUser
        fields = ['username','email','password','password2']

        extra_kwargs = {
            'password': {'write_only':True,'style':{'input_type':'password'}}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError("Password and Password2(Confirm Password) must be same")
        
        return attrs
    
    @transaction.atomic
    def create(self, validated_data):
        password = validated_data['password']
        validated_data.pop('password2')
        user = CustomUser(**validated_data)
        user.set_password(password)
        user.save()

        return user
    
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields = ['product_no','product_name','price']

    def validate(self, attrs):
        if attrs['price'] <= 0:
            raise serializers.ValidationError("Price of the product must be greater than 0")
        
        return attrs
    

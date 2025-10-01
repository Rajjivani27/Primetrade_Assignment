from django.shortcuts import render
from .models import *
from .permissions import *
from .serializers import *
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.response import Response

class CustomUserViewSet(ModelViewSet):
    lookup_field = 'username'
    queryset = CustomUser.objects.all()

    def get_permissions(self):
        if self.action == 'partial_update' or self.action == 'update' or self.action == 'delete':
            return [IsUserOrReadOnly()]
        return [AllowAny()]
    
    def get_serializer(self, *args, **kwargs):
        return CustomUserSerializer(*args,context=self.get_serializer_context(),**kwargs)
    
    def get_serializer_context(self):
        return {'request':self.request}
    
class ProductsViewSet(ModelViewSet):
    lookup_field = 'product_no'
    queryset = Products.objects.all()

    def get_permissions(self):
        if self.action == 'partial_update' or self.action == 'update' or self.action == 'delete':
            return [IsAuthorOrReadOnly()]
        elif self.action == 'create':
            return [IsAuthenticated()]
        return [AllowAny()]
    
    def get_serializer(self, *args, **kwargs):
        return ProductSerializer(*args,context=self.get_serializer_context(),**kwargs)
    
    def get_serializer_context(self):
        return {'request':self.request}
    
    def create(self, request, *args, **kwargs):
        data = request.data
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save(author = request.user)
        return Response(serializer.data,status=status.HTTP_201_CREATED)

# Create your views here.

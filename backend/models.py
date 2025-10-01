from django.db import models
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin
from .managers import CustomUserManager

class CustomUser(AbstractBaseUser,PermissionsMixin):
    email = models.EmailField(unique=True)
    username = models.CharField(unique=True,max_length=50)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.username
    
class Products(models.Model):
    author = models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name='my_products')
    product_no = models.CharField(unique=True,max_length=30)
    product_name = models.CharField(max_length=150)
    price = models.IntegerField()
    list_date = models.DateField(auto_now_add=True)

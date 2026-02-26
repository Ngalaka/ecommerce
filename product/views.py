# from django.shortcuts import render
# Import all Your Class
from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer
from .permissions import IsAdminOrReadOnly
from rest_framework.permissions import AllowAny


# Create your views here.

class ProductViewset(viewsets.ModelViewSet):
  queryset =Product.objects.all()
  serializer_class =ProductSerializer
  permission_classes =[AllowAny]

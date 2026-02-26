# import it
from rest_framework import serializers
# call the model to be use in srializers
from .models import Product

# create class name for the product serializer
# The class name is the any name of your chioce

class ProductSerializer (serializers.ModelSerializer):
  # create another class
   class Meta:
      model = Product
      fields ='__all__'

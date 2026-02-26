from django.db import models

# Create your models here.

# create your class first
class Product(models.Model):
  # initila your field for your database
  name = models.CharField(max_length=200)
  description = models.TextField()
  price = models.DecimalField(max_digits=10, decimal_places=2)
  stock = models.IntegerField()
  created_at = models.DateTimeField(auto_now_add=True)



  def __str__(seif):
      return seif.name

# Type in your Terminal this command

# python manage.py makemigrations
# python manage.py migrate
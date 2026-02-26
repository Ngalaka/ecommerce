from django.urls import path
from . import views

# url configuration

urlpatterns =[
# path("january", views.january),
# path("feb" , views.feb),
# path("march", views.march)
path("<month>", views.monthly_challenge)
]

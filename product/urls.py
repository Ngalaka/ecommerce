# import Method or Object
from django.urls import path, include
from rest_framework.routers import DefaultRouter
# import your ProductViewaet
from .views import ProductViewset


# make use of routers
router = DefaultRouter()
router.register(r'products', ProductViewset, basename= 'products')

urlpatterns =[
    path('', include(router.urls)),
]


# install JWT(login System on its) in your Terminal after writing your urls

# pip install djangorestframework-simplejwt

# Add this in your setting.py under STATICS
# REST_fRAMEWORK ={
#   "DEFAULT-AUTHENTICATION-CLASS":(
#     "rest_framework_simplejwt.authentication.JWTAuthentication"
#   ),
# }


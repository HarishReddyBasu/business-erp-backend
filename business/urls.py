"""
URL configuration for business project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from rest_framework_simplejwt.views import TokenObtainPairView
from django.http import HttpResponse

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def hello(request):
    return Response({"message": "Hello World"})

# from rest_framework import generics
# from django.contrib.auth.models import User
# from rest_framework.serializers import ModelSerializer

# class RegisterSerializer(ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["username", "password"]
#         extra_kwargs = {"password": {"write_only": True}}

#     def create(self, validated_data):
#         return User.objects.create_user(**validated_data)

# class RegisterView(generics.CreateAPIView):
#     serializer_class = RegisterSerializer

urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    # Smoke test
    path('api/hello/', hello),

    # Apps
    path('api/hr/', 
         include('hr_app.urls')
         ),
    path('api/master/', 
         include('master_data_app.urls')
         ),
    path('api/inventory/', 
         include('inventory_app.urls')
         ),
    path('api/outlet/', 
         include('outlet_app.urls')
         ),
    path('api/purchase/', 
         include('purchase_app.urls')
         ),
]
from django.urls import path
from .views import RegisterView
from rest_framework_simplejwt.views import (
    #TokenObtainPairView,
    TokenRefreshView,
)
from .views import RegisterView, MyTokenObtainPairView

urlpatterns = [
    path('api/register/', RegisterView.as_view(), name='register'),
    #path('api/login/', TokenObtainPairView.as_view(), name='login'),
    path('api/login/', MyTokenObtainPairView.as_view(), name='login'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
]
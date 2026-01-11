from django.urls import path

from .views import CartAPI, PlaceOrderAPI, OrderHistoryAPI

urlpatterns = [
    path('api/cart/', CartAPI.as_view()),
    path('api/place-order/', PlaceOrderAPI.as_view()),

    #To update user order history
     path('api/my-orders/', OrderHistoryAPI.as_view()),
]
from django.urls import path
from . import views

# urlpatterns = [
#     path('', views.product_list, name='product_list'),
#     path('<int:pk>/', views.product_detail, name='product_detail'),
# ]

urlpatterns = [
    # # HTML views
    # path('', views.product_list, name='product_list'),
    # path('<int:pk>/', views.product_detail, name='product_detail'),

    # API views
    path('api/products/', views.api_product_list, name='api_product_list'),
    path('api/products/<int:pk>/', views.api_product_detail, name='api_product_detail'),
]


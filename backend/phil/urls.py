# demo/urls.py

from django.urls import path
from .views import ProductDetailView, ProductListCreateView, RegisterView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path('products/', ProductListCreateView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
]

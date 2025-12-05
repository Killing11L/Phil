# demo/urls.py

from django.urls import path
from .views import OrderCreateView, RegisterView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("orders/create/", OrderCreateView.as_view()),
]

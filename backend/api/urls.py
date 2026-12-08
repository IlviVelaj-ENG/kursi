from django.urls import path
from . import views

urlpatterns = [
    path("random-number/", views.random_number, name="random_number"),
    path("random-message/", views.random_message, name="random_message"),
]

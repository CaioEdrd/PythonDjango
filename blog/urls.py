from django.urls import path
from . import views

urlpatterns = [
    path('teste/', views.my_view_teste)
]

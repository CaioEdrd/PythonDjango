"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path
from django.http import HttpResponse

#MVT -> Model (BD) View (Controller) Template

def home (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return HttpResponse("Home") #retorna a resposta para a requisição

def my_view_teste (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return HttpResponse("teste") #retorna a resposta para a requisição

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('teste/', my_view_teste)
]

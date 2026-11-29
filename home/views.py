from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return HttpResponse("Home do APP 1") #retorna a resposta para a requisição
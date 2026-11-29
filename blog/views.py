from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def blog (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return HttpResponse("teste do app") #retorna a resposta para a requisição

def exemplo (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return HttpResponse("teste do caminho 2")
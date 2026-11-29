from django.shortcuts import render
# Create your views here.

def home (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return render(request,
                  "home/index.html") #retorna a resposta para a requisição
from django.shortcuts import render

# Create your views here.

def blog (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return render(request,
                  "blog/index.html") #retorna a resposta para a requisição

def exemplo (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    return render(request,
                  "blog/exemplo.html") #retorna a resposta para a requisição
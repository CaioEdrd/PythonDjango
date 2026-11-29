from django.shortcuts import render
# Create your views here.

def home (request): #cria uma view recebendo uma request como parâmetro
    print("home")
    context = {
        'text' : 'Olá home context',
        'title': 'Home'
    }
    return render(request,
                  "home/index.html",
                  context=context) #retorna a resposta para a requisição
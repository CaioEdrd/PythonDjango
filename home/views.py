from django.shortcuts import render
# Create your views here.

def home (request): #cria uma view recebendo uma request como parâmetro
    print("home")
    context = {
        'text' : 'Olá home context',
        'title': 'Home'
    }
    valorText = context.get('text')
    variavelTeste = "Essa é uma variável teste"
    return render(request,
                  "home/index.html",
                  context={'context': valorText, 'variavelTeste':variavelTeste, 'title':context['title']}) #retorna a resposta para a requisição
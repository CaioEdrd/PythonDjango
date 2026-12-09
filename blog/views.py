from django.shortcuts import render
from django.http import HttpRequest, Http404
from blog.data import posts
# Create your views here.

def blog (request): #cria uma view recebendo uma request como parâmetro
    print("pode ter qualquer coisa aqui")
    context = {
        'texto' : 'Olá blog context',
        'posts':posts,
        'title':'Blog'
    }
    return render(request,
                  "blog/index.html",
                  context) #retorna a resposta para a requisição

def exemplo (request): #cria uma view recebendo uma request como parâmetro
    print("Exemplo")
    context = {
        'text' : 'pode ter qualquer coisa aqui'
    }
    return render(request,
                  "blog/exemplo.html",
                  context) #retorna a resposta para a requisição

def post (request, id):
    found_post = None
    for post in posts:
        if post['id'] == id:
            found_post = post
            break
    if found_post is None:
        raise Http404("Post Não Existe")
    context = {
        'post':found_post,
        'title':found_post['title']
    }
    return render(request,
                  "blog/post.html",
                  context) #retorna a resposta para a requisição

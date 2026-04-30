from django.shortcuts import render

def index(request):
    print("Deu certo!")
    return render(request, "index.html")
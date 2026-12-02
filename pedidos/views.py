from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def cardapio(request):
    return render(request, 'cardapio.html')

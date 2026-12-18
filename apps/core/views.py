from django.shortcuts import render

def index(request):
    return render(request, 'core/index.html')


def projects(request):
    return render(request, 'core/index.html')


def tasks(request):
    return render(request, 'core/index.html')


def reports(request):
    return render(request, 'core/index.html')
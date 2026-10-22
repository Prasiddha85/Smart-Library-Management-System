from django.shortcuts import render

# Create your views here.
from django.shortcuts import render


def dashboard(request):
    return render(request,'home/dashboard.html')

def librarian_dashboard(request):
    return render(request,'home/librarian.html')

def books(request):
    return render(request, 'home/books.html')
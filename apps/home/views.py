from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

from apps.accounts.decorators import librarian_required


def dashboard(request):
    return render(request,'home/dashboard.html')

@librarian_required
def librarian_dashboard(request):
    return render(request,'home/librarian.html')

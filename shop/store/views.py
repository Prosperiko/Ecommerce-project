from django.shortcuts import render

# Create your views here.
from .models import Product

def homepage(request):
    return render(request, 'store/index.html')

def login(request):
    return render(request, 'store/login.html')

def sign_up(request):
    return render(request, 'store/sign_up.html')

def product_list(request):
    products = Product.objects.all()
    # making products a list of all products (objects)
    return render(request, 'store/product_list.html', {'products': products})
from django.shortcuts import render

# Create your views here.
from .models import Product

def product_list(request):
    products = Product.objects.all()
    # making products a list of all products (objects)
    return render(request, 'store/product_list.html', {'products': products})
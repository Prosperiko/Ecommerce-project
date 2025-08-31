from django.contrib import admin

# Register your models here.
#registering store model
from .models import Product

admin.site.register(Product)
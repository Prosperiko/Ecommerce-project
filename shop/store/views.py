from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from .models import Product


def homepage(request):
    return render(request, 'store/index.html')


def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            # find user by email (Note to self that Django default login uses username)
            user = User.objects.get(email=email)
            user = authenticate(request, username=user.username, password=password)

            if user is not None:
                auth_login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                return redirect("product_list")
            else:
                messages.error(request, "Invalid email or password.")
        except User.DoesNotExist:
            messages.error(request, "No account found with that email.")

    return render(request, 'store/login.html')


def sign_up(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("sign_up")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email is already registered.")
            return redirect("sign_up")

        username = email.split("@")[0]  # quick username from email
        user = User.objects.create_user(username=username, email=email, password=password)
        user.first_name = name
        user.save()

        messages.success(request, "Account created successfully! Please login.")
        return redirect("login")

    return render(request, 'store/login.html')  


def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})


# def add_to_cart(request, product_id):
#     product = get_object_or_404(Product, id=product_id)
#     return redirect("cart_detail")

from django.shortcuts import render, get_object_or_404, redirect

# Create your views here.
from django.views.decorators.http import require_POST
from store.models import Product
from .cart import Cart

@require_POST
def cart_add(request, product_id):
    """
    Add a product to the cart (or increase its quantity).
    Enforce POST for safety (no adding via plain links).
    """
    cart = Cart(request)                                            # wrap session in our Cart helper
    product = get_object_or_404(Product, id=product_id)             # 404 if invalid id (secure)
    qty = int(request.POST.get('qty', 1))                           # read quantity from form, default 1
    override = request.POST.get('override', 'false') == 'true'      # allow override mode for quantity updates
    cart.add(product=product, qty=qty, override_qty=override)       # delegate logic to Cart
    return redirect('cart_detail')                                  # go back to cart page

@require_POST
def cart_remove(request, product_id):
    """
    Remove a product line from the cart entirely.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')

def cart_detail(request):
    """
    Display the cart contents.
    """
    cart = Cart(request)
    return render(request, 'cart/detail.html', {
        'cart': cart,                                               # pass the iterable Cart (uses __iter__)
        'cart_count': len(cart),                                    # convenience for badge/summary
        'cart_total': cart.get_total_price(),                       # precomputed total
    })
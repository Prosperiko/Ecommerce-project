from decimal import Decimal
from django.conf import settings
from store.models import Product

CART_SESSION_ID = 'cart'

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_ID)
        if not cart:
            cart = self.session[CART_SESSION_ID] = {}
        self.cart = cart
    
    def add(self, product, qty=1, override_qty = False):
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {'qty':0, 'price': str(product.price)}
        if override_qty:
            self.cart[product_id]['qty'] = qty
        else:
            self.cart[product_id]['qty'] += qty
        if self.cart[product_id]['qty'] <= 0:
            del self.cart[product_id]
        self.session.modified = True

    def remove(self, product):
        """
        Remove a product entirely from the cart.
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.session.modified = True

    def __iter__(self):
        """
        Iterate over the items and attach Product objects + subtotals.
        """
        product_ids = self.cart.keys()

        products = Product.objects.filter(id__in=product_ids)        # fetch their Product rows in one query
        cart_copy = self.cart.copy()
        for product in products:
            item = cart_copy[str(product.id)]
            item['product'] = product                                # attach full product object for templates
            item['price'] = Decimal(item['price'])                   # convert saved string back to Decimal
            item['subtotal'] = item['price'] * item['qty']           # compute per-line total
            yield item                                               # yield dicts like {'product':..., 'qty':..., 'price':..., 'subtotal':...}

    def __len__(self):
        """
        Total quantity of items in the cart.
        """
        return sum(item['qty'] for item in self.cart.values())

    def get_total_price(self):
        """
        Total price across all lines.
        """
        return sum(Decimal(item['price']) * item['qty'] for item in self.cart.values())

    def clear(self):
        """
        Empty the cart (e.g., after checkout).
        """
        self.session[CART_SESSION_ID] = {}
        self.ses
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db.models import Q
from .models import Category, Product
from .cart import Cart
from .forms import CartAddProductForm


def home(request):
    """Home page with featured products and categories."""
    categories = Category.objects.all()
    featured_products = Product.objects.filter(available=True)[:8]
    context = {
        'categories': categories,
        'featured_products': featured_products,
    }
    return render(request, 'shop/home.html', context)


def product_list(request, category_slug=None):
    """Product list, optionally filtered by category."""
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    query = request.GET.get('q', '')
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(sku__icontains=query)
        )

    sort = request.GET.get('sort', 'name')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'newest':
        products = products.order_by('-created')
    else:
        products = products.order_by('name')

    context = {
        'category': category,
        'categories': categories,
        'products': products,
        'query': query,
        'current_sort': sort,
    }
    return render(request, 'shop/product_list.html', context)


def product_detail(request, slug):
    """Single product detail page."""
    product = get_object_or_404(Product, slug=slug, available=True)
    related_products = Product.objects.filter(
        category=product.category,
        available=True
    ).exclude(id=product.id)[:4]
    cart_product_form = CartAddProductForm()

    context = {
        'product': product,
        'related_products': related_products,
        'cart_product_form': cart_product_form,
    }
    return render(request, 'shop/product_detail.html', context)


def about(request):
    """About page."""
    return render(request, 'shop/about.html')


def contact(request):
    """Contact page."""
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        message = request.POST.get('message', '')
        return render(request, 'shop/contact.html', {'sent': True})
    return render(request, 'shop/contact.html')


# ==================== CART VIEWS ====================

@require_POST
def cart_add(request, product_id):
    """Add a product to the cart."""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(
            product=product,
            quantity=cd['quantity'],
            override_quantity=cd['override'],
        )
        messages.success(request, f'{product.name} added to cart!')
    return redirect('shop:cart_detail')


@require_POST
def cart_remove(request, product_id):
    """Remove a product from the cart."""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'{product.name} removed from cart.')
    return redirect('shop:cart_detail')


def cart_detail(request):
    """Display the cart contents."""
    cart = Cart(request)
    # Create update forms for each item
    for item in cart:
        item['update_quantity_form'] = CartAddProductForm(
            initial={'quantity': item['quantity'], 'override': True}
        )
    return render(request, 'shop/cart_detail.html', {'cart': cart})


@require_POST
def cart_clear(request):
    """Clear all items from the cart."""
    cart = Cart(request)
    cart.clear()
    messages.info(request, 'Cart has been cleared.')
    return redirect('shop:cart_detail')


def checkout(request):
    """Checkout page - collect customer info and payment method."""
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('shop:product_list')

    if request.method == 'POST':
        name = request.POST.get('name', '')
        phone = request.POST.get('phone', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address', '')
        notes = request.POST.get('notes', '')
        payment_method = request.POST.get('payment_method', 'cash')

        # Payment method labels
        payment_labels = {
            'zelle': 'Zelle',
            'card': 'Credit/Debit Card',
            'cash': 'Cash on Delivery',
        }
        payment_label = payment_labels.get(payment_method, 'Cash on Delivery')

        # Build WhatsApp message
        msg_lines = [f'NEW ORDER from {name}']
        msg_lines.append(f'Phone: {phone}')
        msg_lines.append(f'Email: {email}')
        msg_lines.append(f'Address: {address}')
        msg_lines.append(f'Payment: {payment_label}')
        msg_lines.append('')
        msg_lines.append('ORDER DETAILS:')
        for item in cart:
            msg_lines.append(
                f'- {item["product"].name} x{item["quantity"]} boxes = ${item["total_price"]:.2f}'
            )
        msg_lines.append('')
        msg_lines.append(f'TOTAL: ${cart.get_total_price():.2f}')
        msg_lines.append(f'Total Boxes: {cart.get_total_boxes()}')
        total_empanadas = cart.get_total_boxes() * 40
        msg_lines.append(f'Total Empanadas: {total_empanadas}')
        if notes:
            msg_lines.append(f'Notes: {notes}')

        whatsapp_message = '%0A'.join(msg_lines)
        whatsapp_url = f'https://wa.me/12675288356?text={whatsapp_message}'

        total_price = cart.get_total_price()
        total_boxes = cart.get_total_boxes()

        # Clear the cart
        cart.clear()

        return render(request, 'shop/checkout_done.html', {
            'whatsapp_url': whatsapp_url,
            'customer_name': name,
            'payment_method': payment_method,
            'payment_label': payment_label,
            'total_price': total_price,
            'total_boxes': total_boxes,
        })

    return render(request, 'shop/checkout.html', {'cart': cart})

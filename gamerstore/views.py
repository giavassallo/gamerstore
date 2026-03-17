from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.contrib.auth.decorators import login_required
from .models import Store, Product, Order, OrderItem, Review
from .forms import VendorRegisterForm, BuyerRegisterForm, StoreForm, ProductForm
from django.contrib.auth import login
from .twitter import post_tweet


# application home
def home(request):
    return render(request, 'home.html')


# to register vendor
def register_vendor(request):
    form = VendorRegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)  
        return redirect('vendor_dashboard')
    return render(request, 'register.html', {'form': form, 'role': 'vendor'})


# to register buyer
def register_buyer(request):
    form = BuyerRegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('browse')
    return render(request, 'register.html', {'form': form, 'role': 'buyer'})


# vendor only dash requiring vendor login
@login_required
def vendor_dashboard(request):
    if request.user_type != 'vendor':
        return redirect('home')
    stores = Store.objects.filter(owner=request.user)
    return render(request, 'vendor_dashboard.html', {'stores': stores})


# store creation dash requiring vendor login
@login_required
def create_store(request):
    form = StoreForm(request.POST or None)
    if form.is_valid():
        store = form.save(commit=False)
        store.owner = request.user
        store.save()

        tweet = f"""
    A New Store Has Been Added!

    Store: {store.name}
    Description: {store.description}
    """
        
        image_path = None
        if store.logo:
            image_path = store.logo.path

        post_tweet(tweet, image_path=image_path)

        return redirect('vendor_dashboard')
    
    return render(request, 'form.html', {'form': form})


# product adding dash requiring vendor login
@login_required
def add_product(request, store_id):
    store = get_object_or_404(Store, id=store_id, owner=request.user)
    form = ProductForm(request.POST or None)

    if form.is_valid():
        product = form.save(commit=False)
        product.store = store
        product.save()

        tweet = f"""
    A New Product JUst Arrived!

    Store: {store.name}
    Product: {product.name}
    Description: {product.descrption}
    """
        image_path = None
        if product.image:
            image_path = product.image.path

        post_tweet(tweet, image_path=image_path)

        return redirect('vendor_dashboard')
    
    return render(request, 'form.html', {'form': form})


# product browsing function
def browse(request):
    products = Product.objects.all()
    return render(request, 'browse.html', {'products': products})


# adding products to cart function requiring buyer login
@login_required
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')


# view cart dash requiring buyer login
@login_required
def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        product = get_object_or_404(Product, id=pid)
        subtotal = product.price * qty
        total += subtotal
        items.append({'product': product, 'qty': qty, 'subtotal': subtotal})
    return render(request, 'cart.html', {'items': items, 'total': total})


# checkout function requiring buyer login
@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('browse')

    order = Order.objects.create(buyer=request.user)
    invoice = "Invoice:\n"

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        if product.stock < quantity:
            return render(request, 'error.html', {'message': f'{product.name} is out of stock'})
        product.stock -= quantity
        product.save()
        OrderItem.objects.create(order=order, product=product, quantity=quantity)
        invoice += f"{product.name} x {quantity}\n"

    # sending complete invoice to buyer post checkout
    send_mail(
        'Your Invoice',
        invoice,
        'admin@gamerstore.com',
        [request.user.email],
        fail_silently=False,
    )

    request.session['cart'] = {}
    return redirect('browse')


# product review function requiring buyer login
@login_required
def leave_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    has_purchased = OrderItem.objects.filter(order__buyer=request.user, product=product).exists()
    if request.method == 'POST':
        Review.objects.create(
            product=product,
            user=request.user,
            content=request.POST.get('content', ''),
            verified=has_purchased
        )
        return redirect('browse')
    return render(request, 'review_form.html', {'product': product})

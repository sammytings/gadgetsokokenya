
from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import Order
import json

def index_view(request):
    categories = [
        {'name': 'Smartphones', 'image_url': '/static/images/smartphone.png'},
        {'name': 'Laptops & Computers', 'image_url': '/static/images/laptop.png'},
        {'name': 'Audio & Headphones', 'image_url': '/static/images/headphones.png'},
        {'name': 'Gaming', 'image_url': '/static/images/controller.png'},
        {'name': 'Smart Home', 'image_url': '/static/images/smart-home.png'},
        {'name': 'Accessories', 'image_url': '/static/images/accessories.png'},
    ]

    products = [
        {'name': 'Smartphone X1', 'price': 699, 'image_url': '/static/images/product1.jpg'},
        {'name': 'Ultra Laptop Pro', 'price': 1299, 'image_url': '/static/images/product2.jpg'},
        {'name': 'Wireless Headphones', 'price': 199, 'image_url': '/static/images/product3.jpg'},
        {'name': 'Smartwatch 5', 'price': 249, 'image_url': '/static/images/product4.jpg'},
        {'name': 'Tablet Z', 'price': 399, 'image_url': '/static/images/product5.jpg'},
    ]

    services = [
        {'name': 'Free Shipping', 'description': 'Fast delivery at no extra cost.', 'image_url': '/static/images/truck.png'},
        {'name': '24/7 Support', 'description': 'Always here to help.', 'image_url': '/static/images/customer-support.png'},
        {'name': 'Warranty & Repairs', 'description': 'Official warranty and service.', 'image_url': '/static/images/warranty.png'},
        {'name': 'Easy Returns', 'description': 'Hassle-free returns policy.', 'image_url': '/static/images/return.png'},
    ]

    return render(request, 'index.html', {
        'categories': categories,
        'products': products,
        'services': services,
    })
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# ---------------- SIGNUP VIEW ---------------- #
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('index')  # Redirect logged-in users

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Basic validation
        if not username or not email or not phone or not password:
            messages.error(request, "All fields are required")
            return render(request, 'signup.html')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return render(request, 'signup.html')

        # Check if username or email exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return render(request, 'signup.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return render(request, 'signup.html')

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        # Optional: save phone number in user profile if you have a profile model
        # Example: request.user.profile.phone = phone

        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'signup.html')
def cart(request):
    cart = request.session.get('cart', [])
    total = sum(item.get('price', 0) for item in cart)

    return render(request, "cart.html", {
        "cart": cart,
        "total": total
    })
# views.py
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, CartItem

@login_required  # optional: remove if you allow guest cart
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')  # redirect to the cart page

# ---------------- LOGIN VIEW ---------------- #
def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('index')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


# ---------------- LOGOUT VIEW ---------------- #
def logout_view(request):
    logout(request)
    messages.success(request, "You have successfully logged out")
    return redirect('login')


def products_view(request):
    # List of products
    products = [
        # Phones
        {"name":"iPhone 13","category":"phone","price":105000,"image":"images/products/phone1.jpg"},
        {"name":"Samsung Galaxy S22","category":"phone","price":96000,"image":"images/products/phone2.jpg"},
        {"name":"Tecno Camon 20","category":"phone","price":24000,"image":"images/products/phone3.jpg"},
        {"name":"Infinix Zero 30","category":"phone","price":30000,"image":"images/products/phone4.jpg"},
        {"name":"Google Pixel 7","category":"phone","price":95000,"image":"images/products/phone5.jpg"},

        # Laptops
        {"name":"Dell Inspiron 15","category":"laptop","price":78000,"image":"images/products/laptop1.jpg"},
        {"name":"HP Pavilion","category":"laptop","price":82000,"image":"images/products/laptop2.jpg"},
        {"name":"MacBook Air M2","category":"laptop","price":140000,"image":"images/products/laptop3.jpg"},
        {"name":"Lenovo ThinkPad","category":"laptop","price":90000,"image":"images/products/laptop4.jpg"},
        {"name":"Asus ROG Laptop","category":"laptop","price":130000,"image":"images/products/laptop5.jpg"},

        # Tablets
        {"name":"Samsung Galaxy Tab","category":"tablet","price":42000,"image":"images/products/tablet1.jpg"},
        {"name":"Apple iPad 10","category":"tablet","price":68000,"image":"images/products/tablet2.jpg"},
        {"name":"Lenovo Tab M10","category":"tablet","price":20000,"image":"images/products/tablet3.jpg"},
        {"name":"Huawei MatePad","category":"tablet","price":35000,"image":"images/products/tablet4.jpg"},
        {"name":"Xiaomi Pad 6","category":"tablet","price":30000,"image":"images/products/tablet5.jpg"},

        # Fridges
        {"name":"Samsung Fridge","category":"fridge","price":55000,"image":"images/products/fridge1.jpg"},
        {"name":"LG Fridge","category":"fridge","price":52000,"image":"images/products/fridge2.jpg"},
        {"name":"Haier Fridge","category":"fridge","price":48000,"image":"images/products/fridge3.jpg"},
        {"name":"Bosch Fridge","category":"fridge","price":60000,"image":"images/products/fridge4.jpg"},
        {"name":"Kenwood Fridge","category":"fridge","price":45000,"image":"images/products/fridge5.jpg"},

        # Accessories (generated/placeholder images)
        {"name":"Bluetooth Speaker","category":"accessory","price":4800,"image":"images/products/accessory1.jpg"},
        {"name":"Wireless Mouse","category":"accessory","price":2800,"image":"images/products/accessory2.jpg"},
        {"name":"Mechanical Keyboard","category":"accessory","price":6500,"image":"images/products/accessory3.jpg"},
        {"name":"Powerbank 20000mAh","category":"accessory","price":3200,"image":"images/products/accessory4.jpg"},
        {"name":"Sony Headphones","category":"accessory","price":12500,"image":"images/products/accessory5.jpg"},
        {"name":"USB-C Hub","category":"accessory","price":3500,"image":"images/products/accessory6.jpg"},
        {"name":"Laptop Sleeve","category":"accessory","price":2200,"image":"images/products/accessory7.jpg"},
        {"name":"HDMI Cable","category":"accessory","price":1200,"image":"images/products/accessory8.jpg"},
        {"name":"Webcam HD","category":"accessory","price":4500,"image":"images/products/accessory9.jpg"},
        {"name":"External SSD 1TB","category":"accessory","price":11500,"image":"images/products/accessory10.jpg"},

        # Additional mixed items to reach ~40
        {"name":"Canon DSLR Camera","category":"accessory","price":88000,"image":"images/products/accessory11.jpg"},
        {"name":"Mini Projector","category":"accessory","price":22000,"image":"images/products/accessory12.jpg"},
        {"name":"TP-Link Router","category":"accessory","price":4200,"image":"images/products/accessory13.jpg"},
        {"name":"Smart Watch","category":"accessory","price":7500,"image":"images/products/accessory14.jpg"},
        {"name":"2TB External HDD","category":"accessory","price":9000,"image":"images/products/accessory15.jpg"},
        {"name":"Logitech Gaming Mouse","category":"accessory","price":4800,"image":"images/products/accessory16.jpg"},
        {"name":"Gaming Headset","category":"accessory","price":7500,"image":"images/products/accessory17.jpg"},
        {"name":"USB Flash Drive 64GB","category":"accessory","price":1200,"image":"images/products/accessory18.jpg"},
        {"name":"VR Headset","category":"accessory","price":45000,"image":"images/products/accessory19.jpg"},
        {"name":"Smart Light Bulb","category":"accessory","price":2500,"image":"images/products/accessory20.jpg"},
    ]

    return render(request, "products.html", {"products": products})



def check(request):

    if request.method == "POST":

        name = request.POST.get("name")
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        items = request.POST.get("items")
        total = request.POST.get("total")

        Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            items=items,
            total=total
        )

        return render(request,"success.html")

    return render(request,"check.html")


def success(request):
    return render(request, "success.html")

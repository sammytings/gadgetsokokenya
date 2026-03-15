from django.urls import path
from . import views

urlpatterns=[
    path('',views.index_view,name="index"),
    path('login/',views.login_view,name="login"),
    path('signin/',views.signup_view,name="signin"),
    path('products/',views.products_view,name="products"),
    path('checkout/',views.check,name="check"),
    path('success/',views.success,name="success"),
    path('cart/',views.cart,name="cart"),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

    path('logout/',views.logout_view,name="logout")

    
]
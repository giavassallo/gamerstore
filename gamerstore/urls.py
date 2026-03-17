from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('browse/', views.browse, name='browse'),
    path('register/buyer/', views.register_buyer, name='register_buyer'),
    path('register/vendor/', views.register_vendor, name='register_vendor'),

    path('vendor/dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('vendor/create_store/', views.create_store, name='create_store'),
    path('vendor/<int:store_id>/add_product/', views.add_product, name='add_product'),

    path('cart/', views.view_cart, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('checkout/', views.checkout, name='checkout'),

    path('product/<int:product_id>/review/', views.leave_review, name='leave_review'),
]
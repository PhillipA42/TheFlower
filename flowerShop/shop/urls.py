from django.urls import path
from . import views

urlpatterns =[
    path('', views.home, name='home'),
    path('flowers/', views.flowerList, name='flower_list'),
    path('flowers/<int:category_id>/', views.flowerList, name='flower_list_category'),
    path('flower/<int:pk>/', views.flowerDetail, name='flower_detail'),
    path('add-to-cart/<int:pk>/', views.addToCart, name='add_to_cart'),
    path('checkout/', views.checkOut, name='checkout'),
    path('order-success/', views.orderSuccess, name='order_success'),
]
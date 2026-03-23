from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from decimal import Decimal
from .models import Flower, Category, Order, OrderItem
from .forms import CheckOutForm, AddToCartForm

# Create your views here.

def home(request):
    featured_flowers = Flower.objects.filter(stock__gt=0)[:6]
    categories = Category.objects.all()
    return render(request, 'shop/home.html', {
        'feature_flowers': featured_flowers,
        'categories': categories
    })


def flowerList(request, category_id=None):
    flowers = Flower.objects.filter(stock__gt=0)
    categories = Category.objects.all()
    
    if category_id:
        flowers = flowers.filter(category_id=category_id)
        
    return render(request, 'shop/flowerList.html', {
        'flowers': flowers,
        'categories': categories,
        'selectedCategory': category_id
    })
        
def flowerDetail(request, pk):
    flower = Flower.objects.get(id=pk)
    form = AddToCartForm()
    return render(request,'shop/flowerDetail.html', {
        'flower', flower,
        'form', form
    })

@login_required
def addToCart(request, pk):
    flower = Flower.objects.get(id=pk)
    form = AddToCartForm(request.POST)
    
    if form.is_valid():
        quantity = form.cleaned_data['quantity']
        if quantity <= flower.stock:
            messages.success(request, f'Added{quantity} x {flower.name} to cart!')
        else:
            messages.error(request, 'Not enough stock available!')
    
    return redirect('flowerDetail', pk=pk)

@login_required
@transaction.atomic
def checkOut(request):
    if request.method == 'POST':
        form = CheckOutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user,
                totalAmount = Decimal('29.99'),
                status = 'PENDING'
            )
            
            OrderItem.objects.create(
                order=order,
                flower_id= 1,
                quantity = 2,
                price = Decimal('14.99')
            )
            
            messages.success(request, 'Order placed successfully!')
            return redirect('orderSuccess')
    else:
        form = CheckOutForm()
    return render(request, 'shop/checkout.html', {'form': form})

def orderSuccess(request):
    return render(request, 'shop/orderSuccess.html')
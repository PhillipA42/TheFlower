from django import forms
from .models import OrderItem, Flower

class CheckOutForm(forms.Form):
    fullName = forms.CharField(max_length=100)
    address = forms.CharField(widget=forms.Textarea)
    phone = forms.CharField(max_length=15)
    email = forms.EmailField()
    
class AddToCartForm(forms.Form):
    quantity = forms.IntegerField(min_value=1, max_value=99, initial=1)
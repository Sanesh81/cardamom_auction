from django import forms
from django.contrib.auth.models import User
from .models import Auction, Bid

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class AuctionForm(forms.ModelForm):
    class Meta:
        model = Auction
        fields = ['product_name', 'description', 'min_price', 'auction_date']

class BidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ['bid_amount']

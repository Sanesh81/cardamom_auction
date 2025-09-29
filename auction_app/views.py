from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm, AuctionForm, BidForm
from .models import Auction, Bid
from django.contrib.auth.decorators import login_required

def home(request):
    auctions = Auction.objects.filter(is_active=True)
    return render(request, 'auction_app/index.html', {'auctions': auctions})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'auction_app/login.html', {'form': form})

from django.contrib.auth import logout
from django.shortcuts import redirect

def user_logout(request):
    logout(request)
    return redirect('index')  # or any named URL where you want to redirect


def user_register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'auction_app/register.html', {'form': form})

@login_required
def dashboard(request):
    auctions = Auction.objects.filter(farmer=request.user)
    return render(request, 'auction_app/dashboard.html', {'auctions': auctions})

@login_required
def add_auction(request):
    if request.method == 'POST':
        form = AuctionForm(request.POST)
        if form.is_valid():
            auction = form.save(commit=False)
            auction.farmer = request.user
            auction.save()
            return redirect('dashboard')
    else:
        form = AuctionForm()
    return render(request, 'auction_app/add_auction.html', {'form': form})

def auction_list(request):
    auctions = Auction.objects.filter(is_active=True)
    return render(request, 'auction_app/auction_list.html', {'auctions': auctions})

def auction_detail(request, auction_id):
    auction = get_object_or_404(Auction, id=auction_id)
    bids = Bid.objects.filter(auction=auction).order_by('-bid_amount')
    return render(request, 'auction_app/auction_detail.html', {'auction': auction, 'bids': bids})

@login_required
def place_bid(request, auction_id):
    auction = get_object_or_404(Auction, id=auction_id)
    if request.method == 'POST':
        form = BidForm(request.POST)
        if form.is_valid():
            bid = form.save(commit=False)
            bid.bidder = request.user
            bid.auction = auction
            bid.save()
            return redirect('my_bids')
    else:
        form = BidForm()
    return render(request, 'auction_app/place_bid.html', {'form': form, 'auction': auction})

@login_required
def my_bids(request):
    bids = Bid.objects.filter(bidder=request.user).order_by('-bid_time')
    return render(request, 'auction_app/my_bids.html', {'bids': bids})

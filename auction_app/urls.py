from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='index'),
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-auction/', views.add_auction, name='add_auction'),
    path('auctions/', views.auction_list, name='auction_list'),
    path('auction/<int:auction_id>/', views.auction_detail, name='auction_detail'),
    path('place-bid/<int:auction_id>/', views.place_bid, name='place_bid'),
    path('my-bids/', views.my_bids, name='my_bids'),
    path('logout/', views.user_logout, name='logout'),

]

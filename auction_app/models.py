from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

class Auction(models.Model):
    farmer = models.ForeignKey(User, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    description = models.TextField()
    min_price = models.DecimalField(max_digits=10, decimal_places=2)
    auction_date = models.DateField()
    is_active = models.BooleanField(default=True)
    auction_date = models.DateTimeField(default=timezone.now)  # <--- ADD THIS
    description = models.TextField(default="No description")   # <--- AND THIS


    def __str__(self):
        return self.product_name

class Bid(models.Model):
    auction = models.ForeignKey(Auction, on_delete=models.CASCADE)
    bidder = models.ForeignKey(User, on_delete=models.CASCADE)
    bid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    bid_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bidder.username}: {self.bid_amount}"

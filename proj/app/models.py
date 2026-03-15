from django.db import models
from django.contrib.auth.models import User

class Order(models.Model):

    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    address = models.TextField()

    items = models.TextField()  # store cart JSON
    total = models.FloatField()

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.FloatField()
    category = models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/')
    views = models.IntegerField(default=0)
    purchases = models.IntegerField(default=0)
    added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def total_price(self):
        return self.product.price * self.quantity   

# Create your models here.

from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator,MaxValueValidator

# Create your models here.

class User(AbstractUser):
    ROLE_CHOICES =[('customer','Customer'),('owner','Restaurant Owner'),('rider','Rider'),('admin','Admin')]
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default='customer')
    phone = models.CharField(max_length=20,blank=True)
    avatar = models.ImageField(upload_to='avatars/',blank=True,null=True)
    
    def __str__ (self):
        return self.username
    
class Address(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='addresses')
    label = models.CharField(max_length=100,default='Home')
    line1 = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    latitude = models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
    longitude = models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
    is_default = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.username}-{self.label}"
    
class Restaurant(models.Model):
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name='restaurants')
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(max_length=200,blank=True)
    tag = models.CharField(max_length=100,null=True,blank=True)
    logo = models.ImageField(upload_to="restaurants/logo",blank=True,null=True)
    banner = models.ImageField(upload_to="restaurants/banner",blank=True,null=True)
    cuisine = models.CharField(max_length=100,blank=True)
    address = models.CharField(max_length=255)
    latitude = models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
    longitude = models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
    opening_time = models.TimeField(null=True,blank=True)
    closing_time = models.TimeField(null=True,blank=True)
    delivery_fee = models.DecimalField(max_digits=6,decimal_places=2,default=0)
    min_order = models.DecimalField(max_digits=6,decimal_places=2,default=0)
    is_open = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    
class Category(models.Model):
    restaurant = models.ForeignKey(Restaurant,on_delete=models.CASCADE,related_name='categories')
    name = models.CharField(max_length=100)
    position = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['position']
        
    def __str__(self):
        return f"{self.restaurant.name}-{self.name}"
    

class MenuItem(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='menu_items')
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=200,blank=True)
    price = models.DecimalField(max_digits=6,decimal_places=2,default=0)
    is_veg = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

class Cart(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name='cart')
    restaurant = models.ForeignKey(Restaurant,on_delete=models.SET_NULL,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Cart Of{self.user.username}"
    
class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE,related_name='items')
    menu_item = models.ForeignKey(MenuItem,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    note = models.CharField(max_length=255,blank=True)
    
    class Meta:
        unique_together = ('cart','menu_item')
        
    def __str__(self):
        return f"{self.menu_item.name} * {self.quantity}"
        
class Coupon(models.Model):
    code = models.CharField(max_length=30,unique=True)
    discount_percent = models.PositiveIntegerField(default=0)
    max_discount = models.DecimalField(max_digits=8,decimal_places=2,null=True,blank=True)
    min_order = models.DecimalField(max_digits=8,decimal_places=2,null=True,blank=True)
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField()
    usage_limit = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.code

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending','Pending'),
        ('accepted','Accepted'),
        ('preparing','Preparing'),
        ('out_for_delivery','Out for Delivery'),
        ('delivered','Delivered'),
        ('cancelled','Cancelled'),
    ]    
        
    user = models.ForeignKey(User,on_delete=models.PROTECT,related_name='orders')
    restaurant = models.ForeignKey(Restaurant,on_delete=models.PROTECT,related_name='orders')
    rider = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name='deliveries')
    delivery_address = models.CharField(max_length=255)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    coupon = models.ForeignKey(Coupon,on_delete=models.SET_NULL,null=True,blank=True)
    discount = models.DecimalField(max_digits=8,decimal_places=2,default=0)
    subtotal = models.DecimalField(max_digits=8,decimal_places=2,default=0)
    delivery_fee = models.DecimalField(max_digits=8,decimal_places=2,default=0)
    discount = models.DecimalField(max_digits=8,decimal_places=2,default=0)
    total = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Order #{self.id}"
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
    menu_item = models.ForeignKey(MenuItem,on_delete=models.SET_NULL,null=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8,decimal_places=2,default=0)
    quantity = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return f"{self.name}*{self.quantity}"
    
class Payment(models.Model):
    METHOD_CHOICES = [('cod','Cash on Delivery'),('esewa','Esewa'),('khalti','Khalti'),('card','Card')]
    STATUS_CHOICES = [('pending','Pending'),('completed','Completed'),('failed','Failed'),('refunded','Refunded')]
    
    order = models.OneToOneField(Order,on_delete=models.CASCADE,related_name='payment')
    method = models.CharField(max_length=20,choices=METHOD_CHOICES,default='cod')
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    amount = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    transaction_id = models.CharField(max_length=100,blank=True)
    paid_at = models.DateTimeField(null=True,blank=True)
    
    def __str__(self):
        return f"Payment for Order #{self.order.id}"


class Review(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='reviews')
    restaurant = models.ForeignKey(Restaurant,on_delete=models.CASCADE,related_name='reviews')
    order = models.OneToOneField(Order,on_delete=models.CASCADE,null=True,blank=True)
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])
    review = models.TextField(max_length=500,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Review by {self.user.username} for {self.restaurant.name}"
    
class Favorite(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='favorites')
    restaurant = models.ForeignKey(Restaurant,on_delete=models.CASCADE)
    
    class Meta: 
        unique_together = ('user','restaurant')
        
    def __str__(self):
        return f"{self.user.username}-{self.restaurant.name}"
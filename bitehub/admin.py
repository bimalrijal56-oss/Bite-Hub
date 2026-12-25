from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *
# Register your models here.

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('Extra',{'fields':('role','phone','avatar')}),)
    list_display = ['username','email','role','is_active']
    list_filter = ['role','is_active']
    
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['user','label','city','is_default']
    search_fields = ['user__username','city']
    
@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['name','owner','cuisine','is_open','is_active']
    search_fields =  ['name','owner__username','cuisine']
    
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name','restaurant','position']
    search_fields = ['name']

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name','category','price','is_veg','is_available']
    search_fields = ['name']

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user','restaurant','updated_at']
    
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart','menu_item','quantity']
    
@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ['code','discount_percent','valid_from','valid_to','is_active']
    search_fields = ['code']
    list_filter = ['is_active']
    
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id','user','restaurant','status','created_at']
    search_fields = ['user__username','restaurant__name']
    list_filter = ['status','created_at']
    inlines = [OrderItemInline]
    
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['order','method','status','amount']
    list_filter = ['method','status']
    
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user','restaurant','rating','created_at']
    list_filter = ['rating']
    
@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user','restaurant']
    
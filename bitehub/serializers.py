from .models import *
from rest_framework import serializers

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True,min_length=8)
    
    class Meta:
        model = User
        fields = ['id','username','email','password','phone','role']
        
    def validate_role(self,value):
        if value == 'admin':
            raise serializers.ValidationError("You cannot register as admin.")
        return value
        
    def create(self,validated_data):
        return User.objects.create_user(**validated_data)
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','username','email','phone','role','avatar']
        read_only_fields = ['role']
        
class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ['id','user','label','line1','city','latitude','longitude','is_default']

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ['id','category','name','description','price','is_veg','is_available']
        
class CategorySerializer(serializers.ModelSerializer):
    menu_items = MenuItemSerializer(many=True,read_only=True)
    
    class Meta:
        model = Category
        fields = ['id','restaurant','name','position','menu_items']

class RestaurantSerializer(serializers.ModelSerializer):
    categories = CategorySerializer(many=True,read_only=True)
    
    class Meta:
        model = Restaurant
        fields = ['id','name', 'banner', 'slug','tag', 'description', 'logo', 'cuisine',
                  'address', 'latitude', 'longitude', 'opening_time', 'closing_time',
                  'delivery_fee', 'min_order', 'is_open','created_at',
                  'categories']
        
class CartItemSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='menu_item.name',read_only=True)
    price = serializers.DecimalField(source='menu_item.price',max_digits=6,decimal_places=2,read_only=True)
    
    class Meta:
        model = CartItem
        fields = ['id','menu_item','name','price','quantity','note']
        
class CartSerializer(serializers.ModelSerializer):
    item = CartItemSerializer(many=True,read_only=True)
    subtotal = serializers.SerializerMethodField()
    
    class Meta:
        model = Cart
        fields = ['id','restaurant','items','subtotal']
        
    def get_subtotal(self,obj):
        return sum(i.menu_item.price * i.quantity for i in obj.items.all() )
    
    
class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id','menu_item','name','price','quantity']
        

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id','method','status','amount','transaction_id','paid_at']
        
        
class OrderSerializer(serializers.ModelSerializer):
    user_name =  serializers.CharField(source='user.username',read_only=True)
    restaurant_name = serializers.CharField(source='restaurant.name',read_only=True)
    items = OrderItemSerializer(many=True,read_only=True)
    payment = PaymentSerializer(read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'user', 'user_name', 'restaurant', 'restaurant_name', 'rider',
                  'delivery_address', 'status', 'coupon', 'subtotal', 'discount',
                  'delivery_fee', 'total', 'items', 'payment', 'created_at', 'updated_at']
        

class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username',read_only=True)
    
    class Meta:
        model = Review
        fields = ['id', 'user', 'user_name', 'restaurant', 'order', 'rating', 'review', 'created_at']
        read_only_fields = ['user','created_at']
        
        
class FavoriteSerializer(serializers.ModelSerializer):
    restaurant_name = serializers.CharField(source='restaurant.name',read_only=True)
    
    class Meta:
        model = Favorite
        fields = ['id','restaurant','restaurant_name']
    
        
        
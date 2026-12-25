from decimal import Decimal
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from rest_framework import generics,permissions
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError,PermissionDenied
from .models import *
from .serializers import *


class IsOwnerRole(permissions.BasePermission):
    def has_permission(self,request,view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.role in ('owner','admin')


def owner_only(qs,request,field):
    if request.method in permissions.SAFE_METHODS or request.user.role == 'admin':
        return qs
    return qs.filter(**{field:request.user})


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class AddressList(generics.ListCreateAPIView):
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)

    def perform_create(self,serializer):
        address = serializer.save(user=self.request.user)
        if address.is_default:
            Address.objects.filter(user=self.request.user).exclude(pk=address.pk).update(is_default=False)


class AddressItem(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)


class RestaurantList(generics.ListCreateAPIView):
    serializer_class = RestaurantSerializer
    permission_classes = [IsOwnerRole]

    def get_queryset(self):
        qs = Restaurant.objects.filter(is_active=True).prefetch_related('categories__menu_items')
        cuisine = self.request.query_params.get('cuisine')
        search = self.request.query_params.get('search')

        if cuisine:
            qs = qs.filter(cuisine__icontains=cuisine)
        if search:
            qs = qs.filter(name__icontains=search)
        return qs

    def perform_create(self,serializer):
        serializer.save(owner=self.request.user)


class RestaurantItem(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = RestaurantSerializer
    permission_classes = [IsOwnerRole]
    lookup_field = 'slug'

    def get_queryset(self):
        return owner_only(Restaurant.objects.all(),self.request,'owner')


class CategoryList(generics.ListCreateAPIView):
    serializer_class = CategorySerializer
    permission_classes = [IsOwnerRole]

    def get_queryset(self):
        qs = Category.objects.prefetch_related('menu_items')
        restaurant = self.request.query_params.get('restaurant')
        return qs.filter(restaurant_id=restaurant) if restaurant else qs

    def perform_create(self,serializer):
        restaurant = serializer.validated_data['restaurant']
        if restaurant.owner != self.request.user and self.request.user.role != 'admin':
            raise PermissionDenied("You are not owner of this restaurant.")
        serializer.save()


class CategoryItem(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CategorySerializer
    permission_classes = [IsOwnerRole]

    def get_queryset(self):
        return owner_only(Category.objects.all(),self.request,'restaurant__owner')


class MenuItemList(generics.ListCreateAPIView):
    serializer_class = MenuItemSerializer
    permission_classes = [IsOwnerRole]

    def get_queryset(self):
        qs = MenuItem.objects.all()
        category = self.request.query_params.get('category')
        return qs.filter(category_id=category) if category else qs

    def perform_create(self,serializer):
        restaurant = serializer.validated_data['category'].restaurant
        if restaurant.owner != self.request.user and self.request.user.role != 'admin':
            raise PermissionDenied("This is not your restaurant")
        serializer.save()


class MenuItemItem(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MenuItemSerializer
    permission_classes = [IsOwnerRole]

    def get_queryset(self):
        return owner_only(MenuItem.objects.all(),self.request,'category__restaurant__owner')


class CartView(generics.RetrieveDestroyAPIView):
    serializer_class = CartSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        cart,_ = Cart.objects.get_or_create(user=self.request.user)
        return cart

    def perform_destroy(self,cart):
        cart.items.all().delete()
        cart.restaurant = None
        cart.save()


class AddToCart(generics.CreateAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request):
        try:
            quantity = int(request.data.get('quantity',1))
        except (TypeError,ValueError):
            raise ValidationError('Quantity must be a number')
        if quantity < 1:
            raise ValidationError('Quantity must be atleast 1')
        try:
            item = MenuItem.objects.select_related('category__restaurant').get(pk=request.data.get('menu_item'),is_available=True)
        except MenuItem.DoesNotExist:
            raise ValidationError('Menu Item doesnt exist or not available')

        cart,_ = Cart.objects.get_or_create(user=request.user)
        restaurant = item.category.restaurant

        if cart.restaurant and cart.restaurant != restaurant:
            cart.items.all().delete()

        cart.restaurant = restaurant
        cart.save()

        cart_item,created = CartItem.objects.get_or_create(cart=cart,menu_item=item,
        defaults={'quantity':quantity,'note':request.data.get('note','')})

        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        return Response(CartSerializer(cart).data,status=201)


class CartItemView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)

    def perform_update(self,serializer):
        if serializer.validated_data.get('quantity',1) < 1:
            raise ValidationError('Quantity must be atleast 1')
        serializer.save(menu_item=serializer.instance.menu_item)


class Checkout(generics.GenericAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self,request):
        cart = Cart.objects.filter(user=request.user).select_related('restaurant').first()
        if not cart or not cart.items.exists():
            raise ValidationError('Cart is empty')

        restaurant = cart.restaurant
        if not restaurant.is_active or not restaurant.is_open:
            raise ValidationError('Restaurant is not active or open')

        address = request.data.get('delivery_address')
        if not address:
            raise ValidationError('Delivery Address is required')

        method = request.data.get('payment_method','cod')
        if method not in dict(Payment.METHOD_CHOICES):
            raise ValidationError('Invalid Payment Method')

        items = list(cart.items.select_related('menu_item'))
        subtotal = sum(i.menu_item.price * i.quantity for i in items)

        if subtotal < restaurant.min_order:
            raise ValidationError(f"Minimum order amount is {restaurant.min_order}")

        coupon,discount = None,Decimal('0')
        code = request.data.get('coupon_code')

        if code:
            now = timezone.now()
            coupon = Coupon.objects.filter(code__iexact=code,is_active=True,valid_from__lte=now,valid_to__gte=now).first()

            if not coupon:
                raise ValidationError('Invalid or expired Coupon Code')

            if Order.objects.filter(coupon=coupon).count() >= coupon.usage_limit:
                raise ValidationError('Coupon usage limit exceeded')

            if coupon.min_order and subtotal < coupon.min_order:
                raise ValidationError(f"Minimum order amount of this coupon is {coupon.min_order}")

            discount = (subtotal * coupon.discount_percent / 100).quantize(Decimal('0.01'))

            if coupon.max_discount:
                discount = min(discount,coupon.max_discount)

        total = subtotal - discount + restaurant.delivery_fee

        order = Order.objects.create(user=request.user,restaurant=restaurant,coupon=coupon,subtotal=subtotal,discount=discount,delivery_fee=restaurant.delivery_fee,delivery_address=address,total=total)

        for i in items:
            OrderItem.objects.create(order=order,menu_item=i.menu_item,name=i.menu_item.name,price=i.menu_item.price,quantity=i.quantity)

        Payment.objects.create(order=order,method=method,amount=total)

        cart.items.all().delete()
        cart.restaurant = None
        cart.save()
        return Response(OrderSerializer(order).data,status=201)


class OrderBase:
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = Order.objects.select_related('payment','restaurant').prefetch_related('items').order_by('-created_at')

        if user.role == 'admin':
            return qs
        if user.role == 'owner':
            return qs.filter(restaurant__owner=user)
        if user.role == 'rider':
            return qs.filter(Q(rider=user) | Q(rider__isnull=True,status__in=['accepted','preparing']))
        return qs.filter(user=user)


class OrderList(OrderBase,generics.ListAPIView):
    pass


class OrderItemView(OrderBase,generics.RetrieveAPIView):
    pass


class OrderStatus(OrderBase,generics.GenericAPIView):
    Allowed = {
        'customer':{'cancelled'},
        'owner':{'accepted','preparing','cancelled'},
        'rider':{'out_for_delivery','delivered'},
        'admin':{s for s,_ in Order.STATUS_CHOICES},
    }

    def post(self,request,pk):
        order = self.get_object()
        user = request.user
        new_status = request.data.get('status')

        if new_status not in self.Allowed.get(user.role,set()):
            raise PermissionDenied('You are not allowed to change this status')
        if order.status in ('delivered','cancelled'):
            raise ValidationError('This order is already closed')
        if user.role == 'customer' and order.status != 'pending':
            raise ValidationError('You can only cancel pending orders')
        if user.role == 'rider' and new_status == 'delivered' and order.status != 'out_for_delivery':
            raise ValidationError('Order must be out for delivery first')

        order.status = new_status
        if user.role == 'rider' and order.rider is None:
            order.rider = user
        order.save()

        if new_status == 'delivered' and order.payment.method == 'cod':
            order.payment.status = 'completed'
            order.payment.paid_at = timezone.now()
            order.payment.save()
        return Response(OrderSerializer(order).data)


class ReviewList(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = Review.objects.order_by('-created_at')
        restaurant = self.request.query_params.get('restaurant')
        return qs.filter(restaurant_id=restaurant) if restaurant else qs

    def perform_create(self,serializer):
        order = serializer.validated_data.get('order')
        if order and (order.user != self.request.user or order.status != 'delivered'):
            raise ValidationError('You can only review your delivered orders')
        serializer.save(user=self.request.user)


class ReviewItem(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = Review.objects.all()

        if self.request.method in permissions.SAFE_METHODS:
            return qs
        return qs.filter(user=self.request.user)


class FavoriteList(generics.ListCreateAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)

    def perform_create(self,serializer):
        serializer.save(user=self.request.user)


class FavoriteItem(generics.DestroyAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)
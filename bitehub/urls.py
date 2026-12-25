from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from .views import *

urlpatterns = [
    #auth
    path('register',RegisterView.as_view(),name='register'),
    path('login',TokenObtainPairView.as_view()),
    path('token/refresh',TokenRefreshView.as_view()),
    path('me',MeView.as_view()),
    
    #address
    path('address',AddressList.as_view()),
    path('address/<int:pk>',AddressItem.as_view()),
    
    # restaurant / menu
    path('restaurant',RestaurantList.as_view()),
    path('restaurant/<slug:slug>',RestaurantItem.as_view()),
    path('category',CategoryList.as_view()),
    path('category/<int:pk>',CategoryItem.as_view()),
    path('menu-item',MenuItemList.as_view()),
    path('menu-item/<int:pk>',MenuItemItem.as_view()),
    
    #cart / checkout
    path('cart',CartView.as_view()),
    path('cart/add',AddToCart.as_view()),
    path('cart/item/<int:pk>',CartItemView.as_view()),
    path('checkout',Checkout.as_view()),
    
    #  orders
    path('order',OrderList.as_view()),
    path('order/<int:pk>',OrderItemView.as_view()),
    path('order/<int:pk>/status',OrderStatus.as_view()),
    
    # review /favorite
    path('review',ReviewList.as_view()),
    path('review/<int:pk>',ReviewItem.as_view()),
    path('favorite',FavoriteList.as_view()),
    path('favorite/<int:pk>',FavoriteItem.as_view()),
    
]
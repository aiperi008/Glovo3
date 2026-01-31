from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserProfileListAPIView, UserProfileDetailAPIView,
    CategoryListAPIView, CategoryDetailAPIView,
    StoreListAPIView, StoreDetailAPIView,
    StoreMenuListAPIView, StoreMenuDetailAPIView,
    ProductListAPIView, ProductDetailAPIView,
    OrderViewSet, ReviewCreateAPIView,
    ContactViewSet, AddressViewSet, CourierProductViewSet,
    RegisterView, LoginView, LogoutView
)

router = DefaultRouter()
router.register(r'orders', OrderViewSet)
router.register(r'contacts', ContactViewSet)
router.register(r'addresses', AddressViewSet)
router.register(r'courier-products', CourierProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('store/', StoreListAPIView.as_view(), name='store_list'),
    path('store/<int:pk>/', StoreDetailAPIView.as_view(), name='store_detail'),
    path('store-menu/', StoreMenuListAPIView.as_view(), name='store_menu_list'),
    path('store-menu/<int:pk>/', StoreMenuDetailAPIView.as_view(), name='store_menu_detail'),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('reviews/', ReviewCreateAPIView.as_view(), name='review_create'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]

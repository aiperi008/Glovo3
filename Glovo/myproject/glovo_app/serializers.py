from rest_framework import serializers
from .models import (
    UserProfile, Category, Store, Contact, Address,
    StoreMenu, Product, Order, CourierProduct, Review
)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password',
                'phone_number', 'date_registered')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'role']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    date_registered = serializers.DateField(format('%d-%m-%Y'))

    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'username', 'email', 'phone_number',
                  'role', 'date_registered']


class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['contact_name', 'contact_number']


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ['address_name']


class StoreMenuNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreMenu
        fields = ['menu_name']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']


class StoreListSerializer(serializers.ModelSerializer):
    category = CategoryListSerializer(read_only=True)

    class Meta:
        model = Store
        fields = ['id', 'store_name', 'store_image', 'category']


class CategoryDetailSerializer(serializers.ModelSerializer):
    stores = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['category_name', 'stores']

    def get_stores(self, obj):
        return StoreListSerializer(obj.stores.all(), many=True).data


class StoreDetailSerializer(serializers.ModelSerializer):
    created_date = serializers.DateField(format('%d-%m-%Y'))
    category = CategoryListSerializer(read_only=True)
    owner = UserProfileListSerializer(read_only=True)
    contacts = ContactSerializer(many=True, read_only=True)
    addresses = AddressSerializer(many=True, read_only=True)
    store_menus = StoreMenuNameSerializer(many=True, read_only=True)
    reviews = serializers.SerializerMethodField()

    class Meta:
        model = Store
        fields = ['store_name', 'store_image', 'description', 'category', 'owner',
                  'created_date', 'contacts', 'addresses', 'store_menus', 'reviews']

    def get_reviews(self, obj):
        return ReviewSerializer(obj.reviews.all(), many=True).data


class StoreMenuListSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreMenu
        fields = ['id', 'menu_name']


class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'product_name', 'product_image', 'price']


class StoreMenuDetailSerializer(serializers.ModelSerializer):
    products = ProductListSerializer(many=True, read_only=True)

    class Meta:
        model = StoreMenu
        fields = ['menu_name', 'products']


class ProductDetailSerializer(serializers.ModelSerializer):
    store = StoreMenuListSerializer(read_only=True)

    class Meta:
        model = Product
        fields = ['product_name', 'product_image', 'product_description', 'price', 'quantity', 'store']


class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    client = UserProfileNameSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ['client', 'rating', 'text', 'created_date', 'store', 'courier']


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class OrderListSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    client = UserProfileListSerializer(read_only=True)
    products = ProductListSerializer(read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'client', 'products', 'status', 'delivery_address', 'created_at']


class OrderDetailSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    client = UserProfileDetailSerializer(read_only=True)
    products = ProductDetailSerializer(read_only=True)
    courier = UserProfileListSerializer(read_only=True)

    class Meta:
        model = Order
        fields = ['client', 'products', 'status', 'delivery_address', 'courier', 'created_at']


class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'


class CourierProductSerializer(serializers.ModelSerializer):
    user = UserProfileListSerializer(read_only=True)
    current_orders = OrderListSerializer(read_only=True)

    class Meta:
        model = CourierProduct
        fields = '__all__'

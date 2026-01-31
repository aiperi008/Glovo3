from django_filters import FilterSet
from .models import Category, Store, Product, Order


class CategoryFilter(FilterSet):
    class Meta:
        model = Category
        fields = {
            'category_name': ['exact', 'icontains']
        }


class StoreFilter(FilterSet):
    class Meta:
        model = Store
        fields = {
            'category': ['exact'],
            'store_name': ['exact', 'icontains']
        }


class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'product_name': ['exact', 'icontains'],
            'store': ['exact']
        }


class OrderFilter(FilterSet):
    class Meta:
        model = Order
        fields = {
            'status': ['exact'],
            'client': ['exact'],
            'courier': ['exact']
        }

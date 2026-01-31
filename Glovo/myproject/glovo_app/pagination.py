from rest_framework.pagination import PageNumberPagination


class StorePagination(PageNumberPagination):
    page_size = 5


class CategoryPagination(PageNumberPagination):
    page_size = 4


class ProductPagination(PageNumberPagination):
    page_size = 6


class OrderPagination(PageNumberPagination):
    page_size = 5

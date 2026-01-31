from .models import Category, Store, StoreMenu, Product
from modeltranslation.translator import TranslationOptions, register


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(Store)
class StoreTranslationOptions(TranslationOptions):
    fields = ('store_name', 'description')


@register(StoreMenu)
class StoreMenuTranslationOptions(TranslationOptions):
    fields = ('menu_name',)


@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'product_description')

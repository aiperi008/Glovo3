from django.contrib import admin
from .models import (
    UserProfile, Category, Store, Contact, Address,
    StoreMenu, Product, Order, CourierProduct, Review
)
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin


class StoreInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = Store
    extra = 0


class ContactInline(admin.TabularInline):
    model = Contact
    extra = 1


class AddressInline(admin.TabularInline):
    model = Address
    extra = 1


class StoreMenuInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = StoreMenu
    extra = 1


class ProductInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = Product
    extra = 1


@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    inlines = [StoreInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Store)
class StoreAdmin(TranslationAdmin):
    inlines = [ContactInline, AddressInline, StoreMenuInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(StoreMenu)
class StoreMenuAdmin(TranslationAdmin):
    inlines = [ProductInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Product)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(UserProfile)
admin.site.register(Contact)
admin.site.register(Address)
admin.site.register(Order)
admin.site.register(CourierProduct)
admin.site.register(Review)

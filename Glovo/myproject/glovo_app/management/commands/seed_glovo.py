from django.core.management.base import BaseCommand
from glovo_app.models import (
    UserProfile, Category, Store, Contact, Address,
    StoreMenu, Product, Review
)


# Пары (ru, en) для категорий, заведений, меню, товаров
CATEGORIES = [
    ('Фастфуд', 'Fast food'),
    ('Бургеры', 'Burgers'),
    ('Кофе и десерты', 'Coffee & desserts'),
    ('Азиатская кухня', 'Asian cuisine'),
]

STORES_DATA = [
    ('KFC Бишкек', 'KFC Bishkek', 'Курица и картофель фри. Доставка по Бишкеку.', 'Chicken and fries. Delivery in Bishkek.'),
    ('AliBurger', 'AliBurger', 'Бургеры и картофель. Популярная сеть в КР.', 'Burgers and fries. Popular chain in Kyrgyzstan.'),
    ('Sierra Coffee', 'Sierra Coffee', 'Кофе и выпечка. Сеть кофеен в Кыргызстане.', 'Coffee and pastries. Coffee chain in Kyrgyzstan.'),
    ('Frutti', 'Frutti', 'Пицца, суши, напитки. Доставка по городу.', 'Pizza, sushi, drinks. City delivery.'),
]

KFC_MENU = ('Основное меню KFC', 'KFC Main menu')
KFC_PRODUCTS = [
    ('Твистер', 'Twister', 'Острый куриный твистер с соусом', 'Spicy chicken twister with sauce'),
    ('Боксмастер', 'Boxmaster', 'Бургер с курицей и сыром', 'Chicken and cheese burger'),
    ('Картофель фри большой', 'Large fries', 'Хрустящая картошка', 'Crispy fries'),
    ('Крылышки 6 шт', '6 pcs wings', 'Острые куриные крылышки', 'Spicy chicken wings'),
    ('Кола 0.5', 'Cola 0.5', 'Напиток', 'Drink'),
    ('Пепперони чиз', 'Pepperoni cheese', 'Пицца с пепперони', 'Pepperoni pizza'),
]

ALI_MENU = ('Бургеры AliBurger', 'AliBurger Burgers')
ALI_PRODUCTS = [
    ('Классик бургер', 'Classic burger', 'Говядина, салат, соус', 'Beef, lettuce, sauce'),
    ('Чизбургер', 'Cheeseburger', 'С двойным сыром', 'With double cheese'),
    ('Двойной бургер', 'Double burger', 'Две котлеты', 'Two patties'),
    ('Картофель фри', 'Fries', 'С соусом на выбор', 'With sauce of choice'),
    ('Наггетсы 9 шт', '9 pcs nuggets', 'Куриные наггетсы', 'Chicken nuggets'),
    ('Милкшейк шоколад', 'Chocolate milkshake', 'Десертный напиток', 'Dessert drink'),
    ('Комбо №1', 'Combo #1', 'Бургер + картофель + напиток', 'Burger + fries + drink'),
]

SIERRA_MENU = ('Кофе и десерты', 'Coffee & desserts')
SIERRA_PRODUCTS = [
    ('Капучино', 'Cappuccino', 'Классический капучино 250 мл', 'Classic cappuccino 250 ml'),
    ('Латте', 'Latte', 'Латте с сиропом на выбор', 'Latte with syrup of choice'),
    ('Американо', 'Americano', 'Эспрессо с водой', 'Espresso with water'),
    ('Круассан', 'Croissant', 'Свежий круассан', 'Fresh croissant'),
    ('Чизкейк', 'Cheesecake', 'Классический чизкейк', 'Classic cheesecake'),
    ('Сэндвич с лососем', 'Salmon sandwich', 'Свежий сэндвич', 'Fresh sandwich'),
]

FRUTTI_MENU = ('Пицца и суши', 'Pizza & sushi')
FRUTTI_PRODUCTS = [
    ('Пицца Маргарита', 'Margherita pizza', 'Томаты, моцарелла, базилик', 'Tomatoes, mozzarella, basil'),
    ('Пицца Пепперони', 'Pepperoni pizza', 'Острая колбаска, сыр', 'Spicy sausage, cheese'),
    ('Ролл Филадельфия', 'Philadelphia roll', 'Лосось, сливочный сыр', 'Salmon, cream cheese'),
    ('Ролл Калифорния', 'California roll', 'Краб, авокадо', 'Crab, avocado'),
    ('Комбо пицца + напиток', 'Pizza + drink combo', 'Пицца 30 см + кола', '30 cm pizza + cola'),
]


def update_translations():
    """Fill _ru and _en for existing records."""
    cats = list(Category.objects.all().order_by('id'))
    for cat, (ru, en) in zip(cats, CATEGORIES):
        cat.category_name_ru = ru
        cat.category_name_en = en
        cat.save()

    for name_ru, name_en, desc_ru, desc_en in STORES_DATA:
        qs = Store.objects.filter(store_name_ru=name_ru) | Store.objects.filter(store_name_en=name_en)
        if not qs.exists():
            qs = Store.objects.filter(store_name=name_ru)
        for store in qs:
            store.store_name_ru = name_ru
            store.store_name_en = name_en
            store.description_ru = desc_ru
            store.description_en = desc_en
            store.save()

    menus_sets = [(KFC_MENU, KFC_PRODUCTS), (ALI_MENU, ALI_PRODUCTS), (SIERRA_MENU, SIERRA_PRODUCTS), (FRUTTI_MENU, FRUTTI_PRODUCTS)]
    for (menu_ru, menu_en), products in menus_sets:
        for sm in StoreMenu.objects.filter(menu_name_ru=menu_ru) | StoreMenu.objects.filter(menu_name_en=menu_en) | StoreMenu.objects.filter(menu_name=menu_ru):
            sm.menu_name_ru = menu_ru
            sm.menu_name_en = menu_en
            sm.save()
        for name_ru, name_en, desc_ru, desc_en in products:
            for p in Product.objects.filter(product_name_ru=name_ru) | Product.objects.filter(product_name_en=name_en) | Product.objects.filter(product_name=name_ru):
                p.product_name_ru = name_ru
                p.product_name_en = name_en
                p.product_description_ru = desc_ru
                p.product_description_en = desc_en
                p.save()


class Command(BaseCommand):
    help = 'Fill DB with establishments in Kyrgyzstan (KFC, AliBurger, etc.), RU + EN'

    def handle(self, *args, **options):
        has_stores = Store.objects.filter(store_name_ru='KFC Бишкек').exists() or Store.objects.filter(store_name='KFC Бишкек').exists()

        if has_stores:
            # Уже есть данные — только обновить переводы
            update_translations()
            self.stdout.write(self.style.SUCCESS('Translations updated (ru + en).'))
            return

        # Пользователи
        owner1, created = UserProfile.objects.get_or_create(
            username='owner_kfc',
            defaults={'email': 'kfc@example.kg', 'first_name': 'Aibek', 'last_name': 'Kulmatov', 'role': 'owner', 'phone_number': '+996555111001'},
        )
        if created:
            owner1.set_password('seedpass123')
            owner1.save()
        owner2, created = UserProfile.objects.get_or_create(
            username='owner_aliburger',
            defaults={'email': 'ali@example.kg', 'first_name': 'Nurlan', 'last_name': 'Aliev', 'role': 'owner', 'phone_number': '+996555222002'},
        )
        if created:
            owner2.set_password('seedpass123')
            owner2.save()
        owner3, created = UserProfile.objects.get_or_create(
            username='owner_sierra',
            defaults={'email': 'sierra@example.kg', 'first_name': 'Madina', 'last_name': 'Orozova', 'role': 'owner', 'phone_number': '+996555333003'},
        )
        if created:
            owner3.set_password('seedpass123')
            owner3.save()
        client, created = UserProfile.objects.get_or_create(
            username='client_bishkek',
            defaults={'email': 'client@example.kg', 'first_name': 'Erlan', 'last_name': 'Bekov', 'role': 'client', 'phone_number': '+996555444004'},
        )
        if created:
            client.set_password('seedpass123')
            client.save()
        courier, created = UserProfile.objects.get_or_create(
            username='courier_delivery',
            defaults={'email': 'courier@example.kg', 'first_name': 'Temir', 'last_name': 'Kurmanov', 'role': 'courier', 'phone_number': '+996555555005'},
        )
        if created:
            courier.set_password('seedpass123')
            courier.save()
        admin_user, _ = UserProfile.objects.get_or_create(
            username='admin_glovo',
            defaults={'email': 'admin@glovo.kg', 'first_name': 'Admin', 'last_name': 'Glovo', 'phone_number': '+996700000000', 'is_staff': True, 'is_superuser': True},
        )
        admin_user.set_password('admin123')
        admin_user.role = 'owner'
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.save()

        self.stdout.write('Users created.')

        # Категории (ru + en)
        cat_fastfood = Category.objects.create(category_name_ru=CATEGORIES[0][0], category_name_en=CATEGORIES[0][1])
        cat_burgers = Category.objects.create(category_name_ru=CATEGORIES[1][0], category_name_en=CATEGORIES[1][1])
        cat_coffee = Category.objects.create(category_name_ru=CATEGORIES[2][0], category_name_en=CATEGORIES[2][1])
        cat_asia = Category.objects.create(category_name_ru=CATEGORIES[3][0], category_name_en=CATEGORIES[3][1])

        # KFC
        n_ru, n_en, d_ru, d_en = STORES_DATA[0]
        store_kfc = Store.objects.create(category=cat_fastfood, store_name_ru=n_ru, store_name_en=n_en, description_ru=d_ru, description_en=d_en, owner=owner1)
        Contact.objects.create(store=store_kfc, contact_name='KFC', contact_number='+996312123456')
        Address.objects.create(store=store_kfc, address_name='Chui 100, Bishkek')
        Address.objects.create(store=store_kfc, address_name='Dordoy plaza')
        menu_kfc = StoreMenu.objects.create(store=store_kfc, menu_name_ru=KFC_MENU[0], menu_name_en=KFC_MENU[1])
        prices_kfc = [350, 320, 150, 280, 80, 450]
        for idx, (name_ru, name_en, desc_ru, desc_en) in enumerate(KFC_PRODUCTS):
            Product.objects.create(store=menu_kfc, product_name_ru=name_ru, product_name_en=name_en, product_description_ru=desc_ru, product_description_en=desc_en, price=prices_kfc[idx])

        # AliBurger
        n_ru, n_en, d_ru, d_en = STORES_DATA[1]
        store_ali = Store.objects.create(category=cat_burgers, store_name_ru=n_ru, store_name_en=n_en, description_ru=d_ru, description_en=d_en, owner=owner2)
        Contact.objects.create(store=store_ali, contact_name='AliBurger', contact_number='+996312987654')
        Address.objects.create(store=store_ali, address_name='Togolok Moldo 55, Bishkek')
        menu_ali = StoreMenu.objects.create(store=store_ali, menu_name_ru=ALI_MENU[0], menu_name_en=ALI_MENU[1])
        prices_ali = [290, 320, 380, 120, 250, 180, 450]
        for idx, (name_ru, name_en, desc_ru, desc_en) in enumerate(ALI_PRODUCTS):
            Product.objects.create(store=menu_ali, product_name_ru=name_ru, product_name_en=name_en, product_description_ru=desc_ru, product_description_en=desc_en, price=prices_ali[idx])

        # Sierra Coffee
        n_ru, n_en, d_ru, d_en = STORES_DATA[2]
        store_sierra = Store.objects.create(category=cat_coffee, store_name_ru=n_ru, store_name_en=n_en, description_ru=d_ru, description_en=d_en, owner=owner3)
        Contact.objects.create(store=store_sierra, contact_name='Sierra', contact_number='+996312555555')
        Address.objects.create(store=store_sierra, address_name='Ibraimova 115, Bishkek')
        Address.objects.create(store=store_sierra, address_name='Chui ave 123')
        menu_sierra = StoreMenu.objects.create(store=store_sierra, menu_name_ru=SIERRA_MENU[0], menu_name_en=SIERRA_MENU[1])
        prices_sierra = [180, 200, 150, 120, 250, 350]
        for idx, (name_ru, name_en, desc_ru, desc_en) in enumerate(SIERRA_PRODUCTS):
            Product.objects.create(store=menu_sierra, product_name_ru=name_ru, product_name_en=name_en, product_description_ru=desc_ru, product_description_en=desc_en, price=prices_sierra[idx])

        # Frutti
        n_ru, n_en, d_ru, d_en = STORES_DATA[3]
        store_frutti = Store.objects.create(category=cat_fastfood, store_name_ru=n_ru, store_name_en=n_en, description_ru=d_ru, description_en=d_en, owner=owner1)
        Contact.objects.create(store=store_frutti, contact_name='Frutti', contact_number='+996312777777')
        Address.objects.create(store=store_frutti, address_name='Kievskaya 95, Bishkek')
        menu_frutti = StoreMenu.objects.create(store=store_frutti, menu_name_ru=FRUTTI_MENU[0], menu_name_en=FRUTTI_MENU[1])
        prices_frutti = [450, 500, 380, 320, 550]
        for idx, (name_ru, name_en, desc_ru, desc_en) in enumerate(FRUTTI_PRODUCTS):
            Product.objects.create(store=menu_frutti, product_name_ru=name_ru, product_name_en=name_en, product_description_ru=desc_ru, product_description_en=desc_en, price=prices_frutti[idx])

        Review.objects.create(client=client, store=store_kfc, rating=5, text='Fast delivery, everything hot. Recommend!')

        self.stdout.write(self.style.SUCCESS(
            'Done: users (admin_glovo / admin123), categories, KFC, AliBurger, Sierra Coffee, Frutti, ru+en.'
        ))

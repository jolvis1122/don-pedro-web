import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'panchita.settings')
django.setup()

from shop.models import Category, Product, Order, OrderItem

print('Eliminando datos anteriores...')
Category.objects.all().delete()
Product.objects.all().delete()
Order.objects.all().delete()

# Una sola categoria: Empanadas
cat, _ = Category.objects.get_or_create(
    slug='empanadas',
    defaults={'name': 'Empanadas', 'description': 'Delicious handmade empanadas with authentic flavors'}
)
print(f'Categoria creada: {cat.name}')

# Los 10 sabores oficiales
products_data = [
    {
        'name': 'Beef',
        'slug': 'beef',
        'price': 2.50,
        'stock': 500,
        'unit': 'unit',
        'sku': 'EMP-001',
        'min_order': 12,
        'description': 'Classic beef empanada filled with seasoned ground beef, onions, and spices. A traditional favorite.',
    },
    {
        'name': 'Beef and Cheese',
        'slug': 'beef-and-cheese',
        'price': 3.00,
        'stock': 500,
        'unit': 'unit',
        'sku': 'EMP-002',
        'min_order': 12,
        'description': 'Seasoned ground beef with melted mozzarella cheese. The perfect combination of savory and cheesy.',
    },
    {
        'name': 'Cheese',
        'slug': 'cheese',
        'price': 2.25,
        'stock': 500,
        'unit': 'unit',
        'sku': 'EMP-003',
        'min_order': 12,
        'description': 'Classic cheese empanada filled with melted mozzarella and white cheese. Simple and delicious.',
    },
    {
        'name': 'Chicken and Cheese',
        'slug': 'chicken-and-cheese',
        'price': 3.00,
        'stock': 500,
        'unit': 'unit',
        'sku': 'EMP-004',
        'min_order': 12,
        'description': 'Shredded chicken with melted mozzarella cheese. Creamy, savory, and always a hit.',
    },
    {
        'name': 'Chicken',
        'slug': 'chicken',
        'price': 2.50,
        'stock': 500,
        'unit': 'unit',
        'sku': 'EMP-005',
        'min_order': 12,
        'description': 'Tender shredded chicken seasoned with onions, peppers, and Latin spices. A crowd pleaser.',
    },
    {
        'name': 'Cheesesteak',
        'slug': 'cheesesteak',
        'price': 3.25,
        'stock': 400,
        'unit': 'unit',
        'sku': 'EMP-006',
        'min_order': 12,
        'description': 'Philly cheesesteak empanada with chopped steak, melted cheese, onions, and peppers. A Philadelphia classic in empanada form.',
    },
    {
        'name': 'Pizza',
        'slug': 'pizza',
        'price': 3.00,
        'stock': 400,
        'unit': 'unit',
        'sku': 'EMP-007',
        'min_order': 12,
        'description': 'Pizza-style empanada with pepperoni, mozzarella cheese, and marinara sauce. Kids and adults love it.',
    },
    {
        'name': 'Buffalo Chicken',
        'slug': 'buffalo-chicken',
        'price': 3.25,
        'stock': 400,
        'unit': 'unit',
        'sku': 'EMP-008',
        'min_order': 12,
        'description': 'Shredded chicken tossed in spicy buffalo sauce with melted cheese. Bold flavor with a kick.',
    },
    {
        'name': 'La Dominicana',
        'slug': 'la-dominicana',
        'price': 3.25,
        'stock': 400,
        'unit': 'unit',
        'sku': 'EMP-009',
        'min_order': 12,
        'description': 'Dominican-style empanada with a special blend of seasoned meat, authentic spices, and traditional flavor. A taste of the island.',
    },
    {
        'name': 'Ham and Cheese',
        'slug': 'ham-and-cheese',
        'price': 2.75,
        'stock': 500,
        'unit': 'unit',
        'sku': 'EMP-010',
        'min_order': 12,
        'description': 'Sliced ham with melted mozzarella cheese. A classic combo that never disappoints.',
    },
]

print('\nCreando productos...')
for prod_data in products_data:
    prod, created = Product.objects.get_or_create(
        slug=prod_data['slug'],
        defaults={**prod_data, 'category': cat}
    )
    status = 'CREADO' if created else 'YA EXISTE'
    print(f'  [{status}] {prod.name} - ${prod.price}')

print(f'\nListo! {Product.objects.count()} sabores cargados.')

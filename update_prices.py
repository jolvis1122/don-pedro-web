import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'panchita.settings')
django.setup()

from shop.models import Product

products = Product.objects.all()
count = products.count()

for prod in products:
    prod.price = 50.00
    prod.unit = 'box'
    prod.min_order = 1
    if '40 empanadas' not in prod.description:
        prod.description = prod.description.rstrip('.') + '. Each box contains 40 empanadas.'
    prod.save()
    print(f'  Actualizado: {prod.name} - ${prod.price} per box (40 units)')

print(f'\nListo! {count} productos actualizados a $50.00 por caja de 40 unidades.')

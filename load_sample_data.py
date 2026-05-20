import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'panchita.settings')
django.setup()

from shop.models import Category, Product, Customer

# Crear categorías
categories_data = [
    {'name': 'Bebidas', 'slug': 'bebidas', 'description': 'Refrescos, jugos, aguas y más'},
    {'name': 'Snacks', 'slug': 'snacks', 'description': 'Botanas, papas, galletas y dulces'},
    {'name': 'Lácteos', 'slug': 'lacteos', 'description': 'Leche, queso, yogurt y crema'},
    {'name': 'Abarrotes', 'slug': 'abarrotes', 'description': 'Arroz, frijoles, aceite y más'},
    {'name': 'Limpieza', 'slug': 'limpieza', 'description': 'Detergentes, jabones y desinfectantes'},
    {'name': 'Cuidado Personal', 'slug': 'cuidado-personal', 'description': 'Shampoo, jabón, pasta dental'},
]

for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(
        slug=cat_data['slug'],
        defaults=cat_data
    )
    if created:
        print(f'  Categoría creada: {cat.name}')

# Crear productos
products_data = [
    # Bebidas
    {'name': 'Coca-Cola 2L (Paquete 6)', 'slug': 'coca-cola-2l-6pack', 'category_slug': 'bebidas', 'price': 12.99, 'stock': 150, 'unit': 'pack', 'sku': 'BEB-001', 'min_order': 5, 'description': 'Paquete de 6 botellas de Coca-Cola de 2 litros. Producto fresco con fecha de caducidad vigente.'},
    {'name': 'Agua Purificada 500ml (Caja 24)', 'slug': 'agua-500ml-caja24', 'category_slug': 'bebidas', 'price': 8.50, 'stock': 200, 'unit': 'box', 'sku': 'BEB-002', 'min_order': 10, 'description': 'Caja de 24 botellas de agua purificada de 500ml.'},
    {'name': 'Jugo de Naranja 1L (Paquete 12)', 'slug': 'jugo-naranja-1l-12pack', 'category_slug': 'bebidas', 'price': 18.75, 'stock': 80, 'unit': 'pack', 'sku': 'BEB-003', 'min_order': 3, 'description': 'Paquete de 12 jugos de naranja natural de 1 litro.'},
    {'name': 'Cerveza Nacional (Caja 24)', 'slug': 'cerveza-nacional-caja24', 'category_slug': 'bebidas', 'price': 24.99, 'stock': 120, 'unit': 'box', 'sku': 'BEB-004', 'min_order': 5, 'description': 'Caja de 24 cervezas nacionales de 355ml.'},
    # Snacks
    {'name': 'Papas Fritas Variadas (Caja)', 'slug': 'papas-fritas-caja', 'category_slug': 'snacks', 'price': 15.50, 'stock': 90, 'unit': 'box', 'sku': 'SNK-001', 'min_order': 5, 'description': 'Caja surtida de papas fritas en diferentes sabores. 30 bolsas individuales.'},
    {'name': 'Galletas Surtidas (Paquete 20)', 'slug': 'galletas-surtidas-20pack', 'category_slug': 'snacks', 'price': 11.25, 'stock': 60, 'unit': 'pack', 'sku': 'SNK-002', 'min_order': 5, 'description': 'Paquete de 20 paquetes de galletas surtidas.'},
    {'name': 'Cacahuates Salados 1kg', 'slug': 'cacahuates-salados-1kg', 'category_slug': 'snacks', 'price': 6.99, 'stock': 100, 'unit': 'unit', 'sku': 'SNK-003', 'min_order': 10, 'description': 'Bolsa de cacahuates salados de 1 kilogramo.'},
    # Lácteos
    {'name': 'Leche Entera 1L (Caja 12)', 'slug': 'leche-entera-1l-caja12', 'category_slug': 'lacteos', 'price': 16.80, 'stock': 75, 'unit': 'box', 'sku': 'LAC-001', 'min_order': 5, 'description': 'Caja de 12 litros de leche entera pasteurizada.'},
    {'name': 'Queso Fresco 500g', 'slug': 'queso-fresco-500g', 'category_slug': 'lacteos', 'price': 4.50, 'stock': 50, 'unit': 'unit', 'sku': 'LAC-002', 'min_order': 10, 'description': 'Queso fresco de 500 gramos. Producto refrigerado.'},
    {'name': 'Yogurt Natural (Paquete 6)', 'slug': 'yogurt-natural-6pack', 'category_slug': 'lacteos', 'price': 7.25, 'stock': 40, 'unit': 'pack', 'sku': 'LAC-003', 'min_order': 8, 'description': 'Paquete de 6 yogurts naturales de 1 litro.'},
    # Abarrotes
    {'name': 'Arroz Premium 5kg', 'slug': 'arroz-premium-5kg', 'category_slug': 'abarrotes', 'price': 5.99, 'stock': 200, 'unit': 'unit', 'sku': 'ABR-001', 'min_order': 20, 'description': 'Bolsa de arroz premium de grano largo, 5 kilogramos.'},
    {'name': 'Frijol Negro 2kg', 'slug': 'frijol-negro-2kg', 'category_slug': 'abarrotes', 'price': 3.75, 'stock': 180, 'unit': 'unit', 'sku': 'ABR-002', 'min_order': 20, 'description': 'Bolsa de frijol negro seleccionado de 2 kilogramos.'},
    {'name': 'Aceite Vegetal 1L (Caja 12)', 'slug': 'aceite-vegetal-1l-caja12', 'category_slug': 'abarrotes', 'price': 22.50, 'stock': 60, 'unit': 'box', 'sku': 'ABR-003', 'min_order': 5, 'description': 'Caja de 12 botellas de aceite vegetal de 1 litro.'},
    {'name': 'Azúcar Estándar 1kg (Paquete 10)', 'slug': 'azucar-1kg-10pack', 'category_slug': 'abarrotes', 'price': 9.99, 'stock': 150, 'unit': 'pack', 'sku': 'ABR-004', 'min_order': 10, 'description': 'Paquete de 10 bolsas de azúcar estándar de 1 kilogramo.'},
    # Limpieza
    {'name': 'Detergente Líquido 5L', 'slug': 'detergente-liquido-5l', 'category_slug': 'limpieza', 'price': 8.99, 'stock': 70, 'unit': 'unit', 'sku': 'LIM-001', 'min_order': 10, 'description': 'Detergente líquido multiusos de 5 litros.'},
    {'name': 'Cloro Desinfectante 4L (Paquete 4)', 'slug': 'cloro-4l-4pack', 'category_slug': 'limpieza', 'price': 12.50, 'stock': 85, 'unit': 'pack', 'sku': 'LIM-002', 'min_order': 5, 'description': 'Paquete de 4 galones de cloro desinfectante.'},
    {'name': 'Jabón de Barra (Caja 48)', 'slug': 'jabon-barra-caja48', 'category_slug': 'limpieza', 'price': 19.99, 'stock': 45, 'unit': 'box', 'sku': 'LIM-003', 'min_order': 3, 'description': 'Caja de 48 barras de jabón para ropa.'},
    # Cuidado Personal
    {'name': 'Shampoo 750ml (Paquete 6)', 'slug': 'shampoo-750ml-6pack', 'category_slug': 'cuidado-personal', 'price': 14.99, 'stock': 55, 'unit': 'pack', 'sku': 'CUI-001', 'min_order': 5, 'description': 'Paquete de 6 botellas de shampoo de 750ml.'},
    {'name': 'Pasta Dental (Caja 24)', 'slug': 'pasta-dental-caja24', 'category_slug': 'cuidado-personal', 'price': 21.50, 'stock': 40, 'unit': 'box', 'sku': 'CUI-002', 'min_order': 3, 'description': 'Caja de 24 tubos de pasta dental de 150ml.'},
    {'name': 'Papel Higiénico (Paquete 12)', 'slug': 'papel-higienico-12pack', 'category_slug': 'cuidado-personal', 'price': 9.75, 'stock': 100, 'unit': 'pack', 'sku': 'CUI-003', 'min_order': 10, 'description': 'Paquete de 12 rollos de papel higiénico doble hoja.'},
]

for prod_data in products_data:
    cat_slug = prod_data.pop('category_slug')
    category = Category.objects.get(slug=cat_slug)
    prod, created = Product.objects.get_or_create(
        slug=prod_data['slug'],
        defaults={**prod_data, 'category': category}
    )
    if created:
        print(f'  Producto creado: {prod.name}')

# Crear clientes de ejemplo
customers_data = [
    {'company_name': 'Tienda La Esperanza', 'contact_name': 'María García', 'email': 'maria@laesperanza.com', 'phone': '(555) 111-2222', 'address': '456 Main St', 'city': 'Los Angeles', 'state': 'CA', 'zip_code': '90001'},
    {'company_name': 'Mini Super El Sol', 'contact_name': 'Juan Pérez', 'email': 'juan@elsol.com', 'phone': '(555) 333-4444', 'address': '789 Oak Ave', 'city': 'Houston', 'state': 'TX', 'zip_code': '77001'},
    {'company_name': 'Restaurante Don Carlos', 'contact_name': 'Carlos López', 'email': 'carlos@doncarlos.com', 'phone': '(555) 555-6666', 'address': '321 Pine Rd', 'city': 'Miami', 'state': 'FL', 'zip_code': '33101'},
]

for cust_data in customers_data:
    cust, created = Customer.objects.get_or_create(
        email=cust_data['email'],
        defaults=cust_data
    )
    if created:
        print(f'  Cliente creado: {cust.company_name}')

print('\n¡Datos de ejemplo cargados exitosamente!')

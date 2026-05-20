from django.contrib import admin
from .models import Category, Product, Customer, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'available', 'unit', 'sku', 'updated']
    list_filter = ['available', 'category', 'unit', 'created', 'updated']
    list_editable = ['price', 'stock', 'available']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'sku', 'description']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'contact_name', 'email', 'phone', 'city', 'state']
    search_fields = ['company_name', 'contact_name', 'email', 'phone']
    list_filter = ['state', 'city']


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'status', 'created', 'get_total_display']
    list_filter = ['status', 'created', 'updated']
    search_fields = ['customer__company_name', 'customer__contact_name']
    list_editable = ['status']
    inlines = [OrderItemInline]

    @admin.display(description='Total')
    def get_total_display(self, obj):
        return f'${obj.get_total():,.2f}'

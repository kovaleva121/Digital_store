from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import Supplier, Product, ProductSupplier


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    """Админ - панель для поставщиков"""
    list_display = ['name', 'type', 'email', 'city', 'supplier_link', 'debt', 'level']
    list_filter = ['country', 'city']
    actions = ['clear_debt']

    def supplier_link(self, obj):
        """Ссылка на поставщика для списка"""
        if obj.supplier:
            url = reverse('admin:networks_supplier_change', args=[obj.supplier.id])
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "—"

    supplier_link.short_description = 'Поставщик'

    @admin.action(description="Очистить задолженность у выбранных поставщиков")
    def clear_debt(self, request, queryset):
        """Очистка задолженности у выбранных поставщиков"""
        updated_count = queryset.update(debt=0)
        self.message_user(request, f"Задолженность очищена для {updated_count} поставщиков")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Админ - панель для продуктов"""
    list_display = ['name', 'model', 'release_date']
    list_filter = ['release_date']


@admin.register(ProductSupplier)
class ProductSupplierAdmin(admin.ModelAdmin):
    """Админ - панель для связи продукта с поставщиком"""
    list_display = ['product', 'supplier']

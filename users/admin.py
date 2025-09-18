from django.contrib import admin
from users.models import User


@admin.register(User)
class AdminUser(admin.ModelAdmin):
    """Админ - панель для пользователя"""
    list_display = ('id', 'email', 'first_name', 'last_name', 'is_active')

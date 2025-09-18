from rest_framework import serializers

from networks.models import Supplier, Product, ProductSupplier


class ProductSerializer(serializers.ModelSerializer):
    """Сериализатор для продукта"""

    class Meta:
        """Метаданные"""
        model = Product
        fields = '__all__'
        read_only_fields = ['owner']


class SupplierSerializer(serializers.ModelSerializer):
    """Сериализатор для поставщика"""

    class Meta:
        """Метаданные"""
        model = Supplier

    fields = '__all__'
    read_only_fields = ['debt']

    def validate(self, data):
        """Запрещает обновление задолженности через API"""
        if 'debt' in data and self.instance and data['debt'] != self.instance.debt:
            raise serializers.ValidationError({
                "debt": "Обновление задолженности запрещено через API"
            })
        return data


class ProductSupplierSerializer(serializers.ModelSerializer):
    """Сериализатор для связи продукта и поставщика"""

    class Meta:
        """Метаданные"""
        model = ProductSupplier
        fields = '__all__'
        read_only_fields = ['owner']

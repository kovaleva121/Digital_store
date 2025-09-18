from rest_framework import viewsets

from django_filters.rest_framework import DjangoFilterBackend

from .models import Supplier, Product, ProductSupplier
from .pagination import MyPagination
from .permissions import IsActiveEmployee
from .serializers import SupplierSerializer, ProductSerializer, ProductSupplierSerializer


class ProductViewSet(viewsets.ModelViewSet):
    """Контроллер для продукта"""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsActiveEmployee]
    pagination_class = MyPagination

    def perform_create(self, serializer):
        """Переопределение создания объекта с привязкой к пользователю"""
        serializer.save(owner=self.request.user)


class ProductSupplierViewSet(viewsets.ModelViewSet):
    """Контроллер для связи продукта с поставщиком"""
    queryset = ProductSupplier.objects.all()
    serializer_class = ProductSupplierSerializer
    permission_classes = [IsActiveEmployee]
    pagination_class = MyPagination

    def perform_create(self, serializer):
        """Переопределение создания объекта с привязкой к пользователю"""
        serializer.save(owner=self.request.user)


class SupplierViewSet(viewsets.ModelViewSet):
    """Контроллер для поставщика"""
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['country']
    permission_classes = [IsActiveEmployee]
    pagination_class = MyPagination

    def perform_create(self, serializer):
        """Переопределение создания объекта с привязкой к пользователю"""
        serializer.save(owner=self.request.user)

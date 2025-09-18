from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .apps import NetworksConfig
from .views import SupplierViewSet, ProductViewSet, ProductSupplierViewSet

app_name = NetworksConfig.name

router = DefaultRouter()
router.register(r'suppliers', SupplierViewSet, basename='supplier')
router.register(r'products', ProductViewSet, basename='product')
router.register(r'product-suppliers', ProductSupplierViewSet, basename='product-supplier')

urlpatterns = [
    path('', include(router.urls)),
]

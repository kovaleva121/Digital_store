from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('networks/', include('networks.urls', namespace='networks')),
    path('users/', include('users.urls', namespace='users')),
]

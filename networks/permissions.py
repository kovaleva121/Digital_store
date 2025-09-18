from rest_framework import permissions


class IsActiveEmployee(permissions.BasePermission):
    """""Разрешение только для активных сотрудников"""""

    def has_object_permission(self, request, view, obj):
        return request.user and request.user.is_authenticated and request.user.is_active

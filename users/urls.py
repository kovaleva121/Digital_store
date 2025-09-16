from django.urls import path
from users.apps import UsersConfig
from users.views import UserUpdateApiView, UserDestroyApiView, UserRetrieveApiView, UserListApiView, UserCreateApiView

app_name = UsersConfig.name

urlpatterns = [
    path("list/", UserListApiView.as_view(), name="user_list"),
    path("<int:pk>/detail/", UserRetrieveApiView.as_view(), name="user_retrieve"),
    path("register/", UserCreateApiView.as_view(), name="user_create"),
    path("<int:pk>/update/", UserUpdateApiView.as_view(), name="user_update"),
    path("<int:pk>/delete/", UserDestroyApiView.as_view(), name="user_delete"),
]

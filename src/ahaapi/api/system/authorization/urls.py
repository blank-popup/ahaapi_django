from django.urls import path

from .views import (
    MyPermissionsView,
    RoleListCreateView,
    RolePermissionView,
    UserRoleView,
)

app_name = "authorization"

urlpatterns = [
    path(
        "me/permissions/",
        MyPermissionsView.as_view(),
        name="my-permissions",
    ),
    path(
        "roles/",
        RoleListCreateView.as_view(),
        name="roles",
    ),
    path(
        "users/roles/",
        UserRoleView.as_view(),
        name="user-roles",
    ),
    path(
        "roles/permissions/",
        RolePermissionView.as_view(),
        name="role-permissions",
    ),
]

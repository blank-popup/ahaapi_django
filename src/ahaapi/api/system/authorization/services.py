from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.db import transaction


class AuthorizationService:
    """Provide role and permission management services."""

    @staticmethod
    def get_user(user_id):
        User = get_user_model()
        return User.objects.get(pk=user_id)

    @staticmethod
    def get_user_roles(user):
        """Return the user's role names."""
        return list(
            user.groups.order_by("name").values_list(
                "name",
                flat=True,
            )
        )

    @staticmethod
    def get_user_permissions(user):
        """Return all effective permissions."""
        if not user.is_active:
            return []

        return sorted(user.get_all_permissions())

    @staticmethod
    def has_permission(user, permission_code):
        """Check whether the user has a permission."""
        if not user.is_active:
            return False

        return user.has_perm(permission_code)

    @staticmethod
    @transaction.atomic
    def create_role(role_name):
        """Create a role if it does not exist."""
        return Group.objects.get_or_create(name=role_name)

    @staticmethod
    @transaction.atomic
    def assign_role(user, role_name):
        """Assign an existing role to a user."""
        group = Group.objects.get(name=role_name)
        user.groups.add(group)
        return group

    @staticmethod
    @transaction.atomic
    def revoke_role(user, role_name):
        """Revoke a role from a user."""
        group = Group.objects.get(name=role_name)
        user.groups.remove(group)

    @staticmethod
    def get_permission(permission_code):
        """Retrieve a permission using app_label.codename."""
        app_label, codename = permission_code.split(".", 1)

        return Permission.objects.get(
            content_type__app_label=app_label,
            codename=codename,
        )

    @staticmethod
    @transaction.atomic
    def assign_permission_to_role(role_name, permission_code):
        """Assign a permission to a role."""
        group = Group.objects.get(name=role_name)
        permission = AuthorizationService.get_permission(
            permission_code
        )

        group.permissions.add(permission)
        return permission

    @staticmethod
    @transaction.atomic
    def revoke_permission_from_role(
        role_name,
        permission_code,
    ):
        """Revoke a permission from a role."""
        group = Group.objects.get(name=role_name)
        permission = AuthorizationService.get_permission(
            permission_code
        )

        group.permissions.remove(permission)

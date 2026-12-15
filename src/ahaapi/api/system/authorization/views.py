from django.contrib.auth.models import Group
from django.core.exceptions import ObjectDoesNotExist
from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import (
    RolePermissionSerializer,
    RoleSerializer,
    UserRoleSerializer,
)
from .services import AuthorizationService


class MyPermissionsView(APIView):
    """Retrieve the current user's roles and permissions."""

    permission_classes = [IsAuthenticated]  # noqa: RUF012

    def get(self, request):
        user = request.user

        return Response({
            "user_id": user.pk,
            "roles": AuthorizationService.get_user_roles(user),
            "permissions": (
                AuthorizationService.get_user_permissions(user)
            ),
        })


class RoleListCreateView(APIView):
    """List and create roles."""

    permission_classes = [IsAdminUser]  # noqa: RUF012

    def get(self, request):
        roles = Group.objects.order_by("name").values(
            "id",
            "name",
        )

        return Response(list(roles))

    def post(self, request):
        serializer = RoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        group, created = AuthorizationService.create_role(
            serializer.validated_data["name"]
        )

        return Response(
            {
                "id": group.pk,
                "name": group.name,
                "created": created,
            },
            status=(
                status.HTTP_201_CREATED
                if created
                else status.HTTP_200_OK
            ),
        )


class UserRoleView(APIView):
    """Assign or revoke a role for a user."""

    permission_classes = [IsAdminUser]  # noqa: RUF012

    def post(self, request):
        serializer = UserRoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data

        try:
            user = AuthorizationService.get_user(data["user_id"])

            AuthorizationService.assign_role(
                user,
                data["role_name"],
            )
        except ObjectDoesNotExist:
            raise NotFound(
                "User or role was not found."
            )

        return Response({
            "message": "Role assigned successfully.",
            "user_id": user.pk,
            "role_name": data["role_name"],
        })

    def delete(self, request):
        serializer = UserRoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data

        try:
            user = AuthorizationService.get_user(data["user_id"])

            AuthorizationService.revoke_role(
                user,
                data["role_name"],
            )
        except ObjectDoesNotExist:
            raise NotFound(
                "User or role was not found."
            )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )


class RolePermissionView(APIView):
    """Assign or revoke a permission for a role."""

    permission_classes = [IsAdminUser]  # noqa: RUF012

    def post(self, request):
        serializer = RolePermissionSerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data

        try:
            AuthorizationService.assign_permission_to_role(
                data["role_name"],
                data["permission_code"],
            )
        except ObjectDoesNotExist:
            raise NotFound(
                "Role or permission was not found."
            )

        return Response({
            "message": "Permission assigned successfully.",
            **data,
        })

    def delete(self, request):
        serializer = RolePermissionSerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data

        try:
            AuthorizationService.revoke_permission_from_role(
                data["role_name"],
                data["permission_code"],
            )
        except ObjectDoesNotExist:
            raise NotFound(
                "Role or permission was not found."
            )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )

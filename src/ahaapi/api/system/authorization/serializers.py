from rest_framework import serializers


class RoleSerializer(serializers.Serializer):
    name = serializers.CharField(
        max_length=150,
        allow_blank=False,
    )


class UserRoleSerializer(serializers.Serializer):
    user_id = serializers.IntegerField(min_value=1)
    role_name = serializers.CharField(max_length=150)


class RolePermissionSerializer(serializers.Serializer):
    role_name = serializers.CharField(max_length=150)
    permission_code = serializers.CharField(max_length=255)

    def validate_permission_code(self, value):
        parts = value.split(".", 1)

        if len(parts) != 2 or not all(parts):
            raise serializers.ValidationError(
                "Permission must use app_label.codename format."
            )

        return value

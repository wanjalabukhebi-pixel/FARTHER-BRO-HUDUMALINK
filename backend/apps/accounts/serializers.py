from django.contrib.auth.models import User
from rest_framework import serializers

from .models import UserProfile


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )
    role = serializers.ChoiceField(
        choices=UserProfile.ROLE_CHOICES
    )
    phone_number = serializers.CharField(
        max_length=20,
        required=False,
        allow_blank=True
    )
    location = serializers.CharField(
        max_length=150,
        required=False,
        allow_blank=True
    )

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "This username is already taken."
            )
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )

        UserProfile.objects.create(
            user=user,
            role=validated_data["role"],
            phone_number=validated_data.get("phone_number", ""),
            location=validated_data.get("location", "")
        )

        return user

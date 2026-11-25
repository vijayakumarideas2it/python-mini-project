from rest_framework import generics
from rest_framework.permissions import AllowAny

from accounts.serializers import RegisterSerializer, StaffCreateSerializer
from accounts.models import User
from accounts.permissions import IsAdminRole


class RegisterAPIView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        User.objects.create_user(
            **serializer.validated_data,
            role=User.Role.CUSTOMER
        )

class StaffCreateAPIView(generics.CreateAPIView):

    serializer_class = StaffCreateSerializer
    permission_classes = [IsAdminRole]

    def perform_create(self, serializer):
        User.objects.create_user(
            **serializer.validated_data
        )

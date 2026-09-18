from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from .models import Member
from .serializers import MemberSerializer

# Create your views here.
class MemberViewSet(ModelViewSet):
    serializer_class = MemberSerializer

    def get_queryset(self):
        return Member.objects.all()
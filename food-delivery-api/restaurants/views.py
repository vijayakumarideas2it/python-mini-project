from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated
from django.http import FileResponse
from rest_framework import status
from django.shortcuts import get_object_or_404
from accounts.permissions import IsRestaurantManager, IsAdminRole
from restaurants.serializers import RestaurantDocumentSerializer, RestaurantSerializer
from restaurants.models import RestaurantDocument

class RestaurantDocumentUploadView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsRestaurantManager
    ]

    parser_classes = [
        MultiPartParser,
        FormParser
    ]

    def post(self, request):

        serializer = RestaurantDocumentSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "message": "Document uploaded successfully",
            "data": serializer.data
        })

class RestaurantDocumentDownloadView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, document_id):

        document = get_object_or_404(
            RestaurantDocument,
            id=document_id
        )

        # Check RBAC and restaurant ownership
        if request.user.role == "ADMIN":
            pass

        elif request.user.role == "RESTAURANT_MANAGER":
            if document.restaurant.manager_id != request.user.id:
                return Response(
                    {"error": "Permission denied"},
                    status=403
                )

        else:
            return Response(
                {"error": "Permission denied"},
                status=403
            )

        return FileResponse(
            document.document.open("rb"),
            as_attachment=True
        )

class RestaurantCreateView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdminRole
    ]

    def post(self, request):

        serializer = RestaurantSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
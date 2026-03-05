from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .models import Book
from .serializers import BookSerializer


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return getattr(obj, 'owner_id', None) == getattr(request.user, 'id', None)


class BookViewSet(viewsets.ModelViewSet):
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["is_published"]
    search_fields = ["title", "author", "description"]
    ordering_fields = ["created_at", "updated_at", "title"]

    def get_queryset(self):
        return Book.objects.filter(owner=self.request.user)


@api_view(["GET"]) 
@permission_classes([permissions.AllowAny])
def ping(request):
    return Response({"status": "ok"})

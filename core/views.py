from rest_framework.response import Response
from .serializers import SignUpSerializer, TagSerializer
from .models import Tag, Article
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, CreateAPIView
from drf_spectacular.utils import extend_schema
from core import serializers
from rest_framework.permissions import IsAuthenticated, BasePermission
from rest_framework.viewsets import ModelViewSet

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user

@extend_schema(
    request=SignUpSerializer,
    responses={201: SignUpSerializer},
)
class SignUpView(CreateAPIView):
    serializer_class = SignUpSerializer

class TagsModelViewSet(ModelViewSet):
    serializer_class = TagSerializer
    queryset = Tag.objects.all()

@extend_schema(
    request=serializers.ArticleSerializer,
    responses={200: serializers.ArticleSerializer},
)
class UserArticleListCreateApiView(ListCreateAPIView):
    serializer_class = serializers.ArticleSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def get_queryset(self):
        return Article.objects.filter(author=self.request.user)

class UserArticleDetailApiView(RetrieveUpdateDestroyAPIView):
    serializer_class = serializers.ArticleSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Article.objects.filter(author=self.request.user)
    

from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from . import views
from rest_framework.routers import DefaultRouter



router = DefaultRouter()
router.register('tags', views.TagsModelViewSet)

urlpatterns = [
    path('api/signup/', views.SignUpView.as_view(), name='sign-up'),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/user/articles/', views.UserArticleListCreateApiView.as_view(), name='user_articles'),
    path('api/user/articles/<int:pk>/', views.UserArticleDetailApiView.as_view(), name='user_article_detail'),
    path('api/', include(router.urls)),
]
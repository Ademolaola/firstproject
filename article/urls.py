from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

# DRF Router for API
router = DefaultRouter()
router.register(r'articles', views.ArticleViewSet)

urlpatterns = [
    # HTML CRUD views
    path('', views.article_list, name='article_list'),
    path('create/', views.article_create, name='article_create'),
    path('<int:pk>/update/', views.article_update, name='article_update'),
    path('<int:pk>/delete/', views.article_delete, name='article_delete'),

    # API routes
    path('api/', include(router.urls)),
]

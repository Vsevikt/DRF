from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("products", views.ProductViewSet, "products_view_set")
router.register("categories", views.CategoryViewSet, "categories_view_set")

urlpatterns = [
    path('', include(router.urls)),
    path('sample/', views.ExampleView.as_view(), name="sample_view"),

    path('categories/', views.CategoryListView.as_view()),
    path('categories/<uuid:id>', views.CategoryView.as_view()),
]

from django.urls import path
from .views import get_product, create_product, product_detail

urlpatterns = [
    path("products/", get_product, name="get_product"),
    path("products/create", create_product, name="create_product"),
    path("products/<int:pk>", product_detail, name="product_detail"),
]
from django.urls import path
from .views import get_order, create_order, order_detail

urlpatterns = [
    path("orders/", get_order, name="get_order"),
    path("orders/create", create_order, name="create_order"),
    path("orders/<int:pk>", order_detail, name="order_detail"),
]
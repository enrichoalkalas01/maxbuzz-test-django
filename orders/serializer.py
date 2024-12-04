from rest_framework import serializers
from .models import Orders
from products.models import Products
from products.serializer import ProductSerializer
from users.models import Users
from users.serializer import UserSerializer

class OrderSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)  # Untuk menampilkan detail produk
    user = UserSerializer(read_only=True)  # Untuk menampilkan detail user
    
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Products.objects.all(), write_only=True, source='product'
    )
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=Users.objects.all(), write_only=True, source='user'
    )

    class Meta:
        model = Orders
        fields = ['id', 'user', 'product', 'product_id', 'user_id', 'order_status', 'created_at', 'updated_at']

    def create(self, validated_data):
        # Gunakan `source` untuk mendapatkan relasi yang di-resolve
        return Orders.objects.create(**validated_data)

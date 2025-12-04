# backend/phil/serializers.py
from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    """商品序列化器"""
    
    class Meta:
        model = Product
        fields = '__all__'  # 包含所有字段
        # 或者明确指定：fields = ['id', 'name', 'description', 'price', 'stock', 'is_active']
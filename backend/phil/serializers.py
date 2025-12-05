from rest_framework import serializers # DRF 提供的数据校验工具
from .models import Order, TruckService # 用来操作的数据库

class OrderCreateSerializer(serializers.ModelSerializer):
    """
    下单时使用的序列化器：负责验证前端数据
    """

    class Meta:
        model = Order
        fields = ["service", "total_amount"]

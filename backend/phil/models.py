# backend/phil/models.py
from django.db import models
from dvadmin.utils.models import CoreModel

class Product(CoreModel):
    """商品模型"""
    name = models.CharField(max_length=200, verbose_name="商品名称")
    description = models.TextField(blank=True, verbose_name="商品描述")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="价格")
    stock = models.IntegerField(default=0, verbose_name="库存数量")
    is_active = models.BooleanField(default=True, verbose_name="是否上架")
    
    class Meta:
        db_table = "phil_product"
        verbose_name = "商品"
        verbose_name_plural = verbose_name
        ordering = ['-create_datetime']  # 按创建时间倒序排列
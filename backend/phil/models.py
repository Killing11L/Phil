from django.db import models # Django 操作数据库的工具箱
from django.conf import settings # 用来拿你当前的 User 模型（dvadmin 的 Users）

class Merchant(models.Model):
    id = models.BigAutoField(primary_key=True)

    '''
    一对一数据
    '''
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE # 如果这个用户被删除,那这个商家也一起删除
    )
    
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)

    is_active = models.BooleanField(default=True)

    '''
    这条商家数据“第一次创建”时
    自动写入当前时间
    你永远不用自己赋值这个字段
    '''
    created_at = models.DateTimeField(auto_now_add=True)
    
    
class TruckService(models.Model):
    """
    货车服务表：商家发布的可被下单的服务
    """

    id = models.BigAutoField(primary_key=True)

    '''
    多对一
    '''
    merchant = models.ForeignKey(
        Merchant,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)


class Order(models.Model):
    """
    订单表：用户下单购买某个货车服务
    """

    id = models.BigAutoField(primary_key=True)

    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    service = models.ForeignKey(
        TruckService,
        on_delete=models.PROTECT
    )

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=20,
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

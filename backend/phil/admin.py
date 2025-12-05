from django.contrib import admin
from .models import Merchant, TruckService, Order


@admin.register(Merchant)
class MerchantAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone", "is_active", "created_at")
    search_fields = ("name", "phone")
    list_filter = ("is_active",)
    ordering = ("-id",)


@admin.register(TruckService)
class TruckServiceAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "merchant", "price", "is_published", "created_at")
    search_fields = ("title",) 
    list_filter = ("is_published",)
    ordering = ("-id",)
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        try:
            merchant = request.user.merchant
        except Merchant.DoesNotExist:
            return qs.none()  # 普通用户没商家身份，看不到任何服务

        return qs.filter(merchant=merchant)
    
    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        if obj is not None:
            try:
                merchant = request.user.merchant
                return obj.merchant == merchant
            except Merchant.DoesNotExist:
                return False
        return True

    def has_delete_permission(self, request, obj=None):
        return self.has_change_permission(request, obj)

    def has_add_permission(self, request):
        # 普通商家可以添加服务
        return True


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "buyer", "service", "total_amount", "status", "created_at") # 数据库显示这些字段
    list_filter = ("status",) # 右侧出现过滤栏
    ordering = ("-id",) # 按 id 倒序排列（最新的在最上面）

    def get_queryset(self, request): # 控制后台列表页显示的所有记录
        """
        重写后台显示的 QuerySet
        """

        qs = super().get_queryset(request) # 调用默认 QuerySet，拿到全部订单

        # 如果是超级管理员，显示全部
        if request.user.is_superuser:
            return qs

        # 否则尝试获取商家信息
        try:
            merchant = request.user.merchant  # 一对一关系
        except Merchant.DoesNotExist:
            return qs.none()  # 普通用户不属于商家，什么都看不到

        # 只显示属于自己服务的订单
        return qs.filter(service__merchant=merchant)
    
    def has_change_permission(self, request, obj=None): # 限制商家只能修改自己订单，同理，你也可以加 has_delete_permission 或 has_add_permission 控制删除/新增权限
        # 超管可以改全部
        if request.user.is_superuser:
            return True

        # 对单个订单对象
        if obj is not None:
            try:
                merchant = request.user.merchant
                return obj.service.merchant == merchant
            except Merchant.DoesNotExist:
                return False

        # 列表页默认返回 True
        return True


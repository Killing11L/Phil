# demo/views.py

from rest_framework.views import APIView # 写 API 的基础类
from rest_framework.response import Response # 返回 JSON
from rest_framework import status # HTTP 状态码
from dvadmin.system.models import Users
from django.contrib.auth.hashers import make_password

from .models import Order, TruckService # Order创建订单， TruckService查服务
from .serializers import OrderCreateSerializer # 校验前端数据

class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []
    
    def get(self, request):
        return Response({"msg": "请使用 POST 方法"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"msg": "用户名和密码不能为空"}, status=400)

        if Users.objects.filter(username=username).exists():
            return Response({"msg": "用户已存在"}, status=400)

        user = Users.objects.create(
            username=username,
            password=make_password(password)
        )

        return Response({"msg": "注册成功"}, status=201)
    
    
class OrderCreateView(APIView):
    """
    用户下单接口
    """

    def post(self, request):
        """
        创建订单（下单）
        """

        serializer = OrderCreateSerializer(data=request.data) # 将前端的JSON数据传入解析器

        if not serializer.is_valid(): # 解析JSON数据
            return Response(
                {"msg": "参数错误", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        service = serializer.validated_data["service"]
        total_amount = serializer.validated_data["total_amount"]

        # ✅ 如果服务未上架，不允许下单
        if not service.is_published:
            return Response(
                {"msg": "该服务未上架"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ 创建订单，实际写数据库的，
        order = Order.objects.create(
            buyer=request.user,
            service=service,
            total_amount=total_amount,
            status="pending"
        )

        return Response(
            {
                "msg": "下单成功",
                "order_id": order.id,
                "status": order.status,
                "total_amount": float(order.total_amount)
            },
            status=status.HTTP_201_CREATED
        )

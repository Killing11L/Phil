# demo/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer
from dvadmin.system.models import Users
from django.contrib.auth.hashers import make_password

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



class ProductListCreateView(APIView):
    def get(self, request):
        products = Product.objects.filter(is_active=True)
        serializer = ProductSerializer(products, many=True)
        return Response({
            "code": 2000,
            "msg": "获取成功",
            "data": serializer.data
        })
    
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "code": 2000,
                "msg": "创建成功",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            "code": 4000,
            "msg": "数据验证失败",
            "data": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailView(APIView):
    """商品详情、更新、删除"""
    
    def get(self, request, pk):
        """获取单个商品详情"""
        try:
            product = Product.objects.get(pk=pk)
            serializer = ProductSerializer(product)
            return Response({
                "code": 2000,
                "msg": "获取成功",
                "data": serializer.data
            })
        except Product.DoesNotExist:
            return Response({
                "code": 4004,
                "msg": "商品不存在"
            }, status=status.HTTP_404_NOT_FOUND)
    
    def put(self, request, pk):
        """更新商品"""
        try:
            product = Product.objects.get(pk=pk)
            serializer = ProductSerializer(product, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "code": 2000,
                    "msg": "更新成功",
                    "data": serializer.data
                })
            return Response({
                "code": 4000,
                "msg": "数据验证失败",
                "data": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        except Product.DoesNotExist:
            return Response({
                "code": 4004,
                "msg": "商品不存在"
            }, status=status.HTTP_404_NOT_FOUND)
    
    def delete(self, request, pk):
        """删除商品（软删除）"""
        try:
            product = Product.objects.get(pk=pk)
            product.is_active = False
            product.save()
            return Response({
                "code": 2000,
                "msg": "删除成功"
            })
        except Product.DoesNotExist:
            return Response({
                "code": 4004,
                "msg": "商品不存在"
            }, status=status.HTTP_404_NOT_FOUND)
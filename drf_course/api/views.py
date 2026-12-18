from django.db.models import Max
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
from rest_framework.response import Response
from rest_framework.views import APIView

from api.filters import ProductFilter, InStockFilterBackend
from api.models import Product, Order
from api.serializers import ProductSerializer, OrderSerializer, ProductInfoSerializer


class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filterset_class = ProductFilter
    filter_backends = (
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
        InStockFilterBackend,
    )
    search_fields = ('name', 'description')
    ordering_fields = ('name', 'price', 'stock')
    ordering = ('name',)
    pagination_class = LimitOffsetPagination
    pagination_class.default_limit = 3
    pagination_class.max_limit = 5

    # pagination_class = PageNumberPagination
    # pagination_class.page_size = 3
    # pagination_class.page_size_query_param = 'page_size'
    # pagination_class.max_page_size = 5

    def get_permissions(self):
        if self.request.method == 'POST':
            self.permission_classes = (permissions.IsAdminUser,)

        return super().get_permissions()


class ProductDetailUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_url_kwarg = 'product_id'

    def get_permissions(self):
        if self.request.method in ('PUT', 'PATCH', 'DELETE'):
            self.permission_classes = (permissions.IsAdminUser,)

        return super().get_permissions()


class OrderListAPIView(generics.ListAPIView):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer


class UserOrderListAPIView(generics.ListAPIView):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(user=self.request.user)


class ProductInfoAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductInfoSerializer({
            'products': products,
            'count': len(products),
            'max_price': products.aggregate(max_price=Max('price'))['max_price'],
        })
        return Response(serializer.data)

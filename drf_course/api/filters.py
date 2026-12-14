from django_filters.rest_framework import FilterSet
from rest_framework.filters import BaseFilterBackend

from api.models import Product


class InStockFilterBackend(BaseFilterBackend):
    def filter_queryset(self, request, queryset, view):
        return queryset.filter(stock__gt=0)


class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'name': ('iexact', 'icontains'),
            'price': ('exact', 'lt', 'gt', 'range'),
        }

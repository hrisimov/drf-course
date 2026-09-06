from django.contrib import admin
from django.contrib.auth import get_user_model

from api.models import Order, OrderItem

UserModel = get_user_model()


class OrderItemInLine(admin.TabularInline):
    model = OrderItem


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = (OrderItemInLine,)


admin.site.register(UserModel)

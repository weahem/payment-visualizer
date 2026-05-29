from django.contrib import admin
from .models import Payer, Payment


@admin.register(Payer)
class PayerAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'country')
    search_fields = ('first_name', 'last_name', 'country')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'payer', 'amount', 'percent', 'pay_date')
    list_filter = ('percent', 'pay_date')
    search_fields = ('payer__first_name', 'payer__last_name')
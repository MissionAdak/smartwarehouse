from django.contrib import admin
from .models import InventoryItem

@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'sku', 'current_stock', 'reorder_threshold')
    search_fields = ('product_name', 'sku')
    list_filter = ('current_stock',)

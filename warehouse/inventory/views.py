from django.shortcuts import render
from .models import InventoryItem

def inventory_dashboard(request):
    items = InventoryItem.objects.all().order_by('product_name')
    context = {'inventory_items': items}
    return render(request, 'inventory_dashboard.html', context)

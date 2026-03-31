import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'warehouse.settings')
django.setup()

from inventory.models import InventoryItem

# Clear existing just in case
InventoryItem.objects.all().delete()

InventoryItem.objects.create(product_name="Ergonomic Mouse", sku="EM-001", current_stock=45, reorder_threshold=15)
InventoryItem.objects.create(product_name="Mechanical Keyboard", sku="MK-200", current_stock=8, reorder_threshold=20) # Low stock
InventoryItem.objects.create(product_name="27-inch 4K Monitor", sku="MN-4K27", current_stock=3, reorder_threshold=10) # Low stock
InventoryItem.objects.create(product_name="USB-C Hub", sku="UH-099", current_stock=120, reorder_threshold=50)
InventoryItem.objects.create(product_name="Laptop Stand", sku="LS-004", current_stock=22, reorder_threshold=20)
print("Seed data loaded successfully!")

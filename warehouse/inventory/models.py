from django.db import models

class InventoryItem(models.Model):
    product_name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)
    current_stock = models.IntegerField(default=0)
    reorder_threshold = models.IntegerField(default=10)

    def __str__(self):
        return self.product_name

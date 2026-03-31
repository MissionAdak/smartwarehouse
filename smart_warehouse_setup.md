# Smart Warehouse Inventory Alert System

Here is the complete code and setup guide for your Django MVT application.

## 1. The Model (`models.py`)
This defines the structure of your inventory items in the database.

```python
from django.db import models

class InventoryItem(models.Model):
    product_name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)
    current_stock = models.IntegerField(default=0)
    reorder_threshold = models.IntegerField(default=10)

    def __str__(self):
        return self.product_name
```

## 2. The Admin (`admin.py`)
This configuration allows you to easily manage your inventory items through the built-in Django admin interface.

```python
from django.contrib import admin
from .models import InventoryItem

@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'sku', 'current_stock', 'reorder_threshold')
    search_fields = ('product_name', 'sku')
    list_filter = ('current_stock',)
```

## 3. The View (`views.py`)
This function fetches the data from the database and passes it to your template.

```python
from django.shortcuts import render
from .models import InventoryItem

def inventory_dashboard(request):
    # Fetch all items from the database
    items = InventoryItem.objects.all().order_by('product_name')
    
    # Pass the items to the template via context
    context = {
        'inventory_items': items
    }
    return render(request, 'inventory_dashboard.html', context)
```

## 4. The URLs (`urls.py`)
This controls the routing for your app. Create this file inside your app folder.

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inventory_dashboard, name='inventory_dashboard'),
]
```

*(Note: Don't forget to include this app's urls in your main project's `urls.py`! You will see how in the Setup Instructions below).*

## 5. The Template (`inventory_dashboard.html`)
This is the modern HTML dashboard using Bootstrap 5 to display the inventory and highlight low stock.

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Warehouse Dashboard</title>
    <!-- Bootstrap 5 CDN -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        body {
            background-color: #f8f9fa;
            font-family: 'Inter', sans-serif;
        }
        .dashboard-container {
            max-width: 1000px;
            margin: 40px auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.05);
        }
        .table-hover tbody tr:hover {
            background-color: #f1f3f5;
        }
        /* Custom Glowing Badge Animation */
        .badge-danger-glow {
            background-color: #dc3545;
            box-shadow: 0 0 8px rgba(220, 53, 69, 0.6);
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0% { box-shadow: 0 0 0 0 rgba(220, 53, 69, 0.7); }
            70% { box-shadow: 0 0 0 6px rgba(220, 53, 69, 0); }
            100% { box-shadow: 0 0 0 0 rgba(220, 53, 69, 0); }
        }
    </style>
</head>
<body>

<div class="container dashboard-container">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h2 class="fw-bold text-dark m-0">📦 Smart Warehouse Inventory</h2>
        <span class="text-muted">Live Stock Tracker</span>
    </div>

    <div class="table-responsive">
        <table class="table table-hover align-middle border">
            <thead class="table-light">
                <tr>
                    <th>Product Name</th>
                    <th>SKU</th>
                    <th>Current Stock</th>
                    <th>Reorder Threshold</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                {% for item in inventory_items %}
                    <!-- Dynamically apply 'table-danger' class if stock is critically low -->
                    <tr class="{% if item.current_stock < item.reorder_threshold %}table-danger{% endif %}">
                        <td class="fw-medium">{{ item.product_name }}</td>
                        <td class="text-muted">{{ item.sku }}</td>
                        <td class="fw-bold fs-5">{{ item.current_stock }}</td>
                        <td>{{ item.reorder_threshold }}</td>
                        <td>
                            <!-- Visual Badge Logic -->
                            {% if item.current_stock < item.reorder_threshold %}
                                <span class="badge badge-danger-glow rounded-pill px-3 py-2">REORDER REQUIRED</span>
                            {% else %}
                                <span class="badge bg-success rounded-pill px-3 py-2">In Stock</span>
                            {% endif %}
                        </td>
                    </tr>
                {% empty %}
                    <tr>
                        <td colspan="5" class="text-center py-4 text-muted">
                            No inventory items found. Add some in the Django Admin!
                        </td>
                    </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

---

## 🚀 Setup Instructions

Follow these step-by-step terminal commands to initialize your completely responsive Django project:

### 1. Initialize the Project & App
```powershell
# Create and activate a Virtual Environment (Recommended on Windows)
python -m venv venv
.\venv\Scripts\activate

# Install Django
pip install django

# Create the Django Project named 'warehouse'
django-admin startproject warehouse
cd warehouse

# Create the Inventory App
python manage.py startapp inventory
```

### 2. Configure Settings & Structure
Inside `warehouse/settings.py`, add the `inventory` app to your `INSTALLED_APPS` and update the `DIRS` array in `TEMPLATES`:
```python
INSTALLED_APPS = [
    # ... builtins
    'inventory',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'], # Added to support a global templates folder
        'APP_DIRS': True,
        # ...
    },
]
```

Inside `warehouse/urls.py` (the project-level one), include your app URLs:
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inventory.urls')), 
]
```

### 3. Create Key Project Files
- Create the 4 Python files provided above (`models.py`, `admin.py`, `views.py`, `urls.py`) inside your `warehouse/inventory/` app folder (replacing the default empty ones).
- At the root `warehouse` directory (next to `manage.py`), create a folder called `templates`. Inside that, save `inventory_dashboard.html`.

### 4. Make Migrations
```powershell
# Create database tables for your InventoryItem model
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)
```powershell
# Follow the prompt to establish admin credentials for your login panel
python manage.py createsuperuser
```

### 6. Run the Server
```powershell
python manage.py runserver
```

### Final Result
- Open your browser and navigate to `http://127.0.0.1:8000/admin`. Log in, and create a few `InventoryItem` records.
- Visit `http://127.0.0.1:8000/` and you will see your amazing functional Stock table update instantly based on logic!

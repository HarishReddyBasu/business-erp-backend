from django.contrib import admin
from master_data_app.models import (
    Brand, Category, ProductMaster, MeasurementMaster,
    ProductDimension, Supplier, ProductSupplier,
    CustomerMaster, Outlet, Warehouse
)

admin.site.register(Brand)
admin.site.register(Category)
admin.site.register(ProductMaster)
admin.site.register(MeasurementMaster)
admin.site.register(ProductDimension)
admin.site.register(Supplier)
admin.site.register(ProductSupplier)
admin.site.register(CustomerMaster)
admin.site.register(Outlet)
admin.site.register(Warehouse)
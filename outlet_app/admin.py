from django.contrib import admin
from outlet_app.models import (
    OutletStock,
    Sale,
    SaleItem,
    SaleReturn,
    OutletOrderRequest,
    OutletOrderRequestItem,
)

admin.site.register(OutletStock)
admin.site.register(Sale)
admin.site.register(SaleItem)
admin.site.register(SaleReturn)
admin.site.register(OutletOrderRequest)
admin.site.register(OutletOrderRequestItem)

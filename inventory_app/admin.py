from django.contrib import admin
from inventory_app.models import (
    Stock,
    StockMovement,
    StockTransferRequest,
    StockTransferRequestItem,
    StockTransfer,
    StockAdjustment,
)

admin.site.register(Stock)
admin.site.register(StockMovement)
admin.site.register(StockTransferRequest)
admin.site.register(StockTransferRequestItem)
admin.site.register(StockTransfer)
admin.site.register(StockAdjustment)

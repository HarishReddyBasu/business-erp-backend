from django.contrib import admin
from purchase_app.models import (
    PurchaseOrder,
    PurchaseOrderItem,
    GRN,
    GRNItem,
    SupplierInvoice,
    PaymentRecord,
)

admin.site.register(PurchaseOrder)
admin.site.register(PurchaseOrderItem)
admin.site.register(GRN)
admin.site.register(GRNItem)
admin.site.register(SupplierInvoice)
admin.site.register(PaymentRecord)

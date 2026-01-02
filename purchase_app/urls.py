# purchase_app/urls.py

from django.urls import path

from purchase_app.views.purchase_order_views import purchase_order_list,purchase_order_detail
from purchase_app.views.purchase_order_item_views import purchase_order_item_list,purchase_order_item_detail
from purchase_app.views.grn_views import grn_list,grn_detail
from purchase_app.views.grn_item_views import (grn_item_list,grn_item_detail,)
from purchase_app.views.supplier_invoice_views import (supplier_invoice_list,supplier_invoice_detail,)
from purchase_app.views.payment_record_views import (payment_record_list,payment_record_detail,)

urlpatterns = [

    # -------------------- Purchase Orders --------------------
    path("purchase-orders/", purchase_order_list, name="purchase-order-list"),
    path("purchase-orders/<uuid:uuid_code>/", purchase_order_detail, name="purchase-order-detail"),

    # -------------------- Purchase Order Items --------------------
    path("purchase-order-items/", purchase_order_item_list, name="purchase-order-item-list"),
    path("purchase-order-items/<uuid:uuid_code>/", purchase_order_item_detail, name="purchase-order-item-detail"),

    # -------------------- GRN --------------------
    path("grns/", grn_list, name="grn-list"),
    path("grns/<uuid:uuid_code>/", grn_detail, name="grn-detail"),

    # -------------------- GRN Items --------------------
    path("grn-items/", grn_item_list, name="grn-item-list"),
    path("grn-items/<uuid:uuid_code>/", grn_item_detail, name="grn-item-detail"),

    # -------------------- Supplier Invoices --------------------
    path("supplier-invoices/", supplier_invoice_list, name="supplier-invoice-list"),
    path("supplier-invoices/<uuid:uuid_code>/", supplier_invoice_detail, name="supplier-invoice-detail"),

    # -------------------- Payments --------------------
    path("payments/", payment_record_list, name="payment-list"),
    path("payments/<uuid:uuid_code>/", payment_record_detail, name="payment-detail"),
]

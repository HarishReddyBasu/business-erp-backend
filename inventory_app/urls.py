from django.urls import path

from inventory_app.views.stock_views import (
    stock_list,
    stock_by_product,
    stock_by_warehouse,
    stock_by_outlet,
)

from inventory_app.views.stock_movement_views import (
    stock_movement_list,
    stock_movement_by_product,
    stock_movement_by_warehouse,
    stock_movement_by_outlet,
)

from inventory_app.views.stock_transfer_request_views import (
    stock_transfer_request_list,
    stock_transfer_request_create,
    stock_transfer_request_detail,
)

from inventory_app.views.stock_transfer_request_item_views import (
    stock_transfer_request_item_list,
    stock_transfer_request_item_create,
)

from inventory_app.views.stock_transfer_views import (
    stock_transfer_list,
    stock_transfer_create,
    stock_transfer_detail,
    stock_transfer_receive,
)

from inventory_app.views.stock_adjustment_views import (
    stock_adjustment_list,
    stock_adjustment_create,
    stock_adjustment_detail,
)

urlpatterns = [

    # ---------------- STOCK ----------------
    path("inventory/stocks/", stock_list, name="stock-list"),
    path("inventory/stocks/product/<uuid:product_uuid>/", stock_by_product, name="stock-by-product"),
    path("inventory/stocks/warehouse/<uuid:warehouse_uuid>/", stock_by_warehouse, name="stock-by-warehouse"),
    path("inventory/stocks/outlet/<uuid:outlet_uuid>/", stock_by_outlet, name="stock-by-outlet"),


    # ---------------- STOCK MOVEMENTS ----------------
    path("inventory/stock-movements/", stock_movement_list, name="stock-movement-list"),
    path("inventory/stock-movements/product/<uuid:product_uuid>", stock_movement_by_product,name="stock-movement-by-product"),
    path("inventory/stock-movements/warehouse/<uuid:warehouse_uuid>",  stock_movement_by_warehouse, name="stock-movement-by-warehouse"),
    path("inventory/stock-movements/outlet/<uuid:outlet_uuid>",stock_movement_by_outlet, name="stock-movement-by-outlet"),


    # ---------------- STOCK TRANSFER REQUEST ----------------
    path("inventory/stock-transfer-requests/", stock_transfer_request_list, name="stock-transfer-request-list"),
    path("inventory/stock-transfer-requests/create/", stock_transfer_request_create, name="stock-transfer-request-create"),
    path("inventory/stock-transfer-requests/<uuid:request_uuid>/",stock_transfer_request_detail,name="stock-transfer-request-detail"),


    # ---------------- STOCK TRANSFER REQUEST ITEMS ----------------
    path("inventory/stock-transfer-requests/<uuid:request_uuid>/items/",stock_transfer_request_item_list,name="stock-transfer-request-item-list"),
    path("inventory/stock-transfer-requests/<uuid:request_uuid>/items/create/",stock_transfer_request_item_create,name="stock-transfer-request-item-create"),


    # ---------------- STOCK TRANSFER ----------------
    path("inventory/stock-transfers/", stock_transfer_list, name="stock-transfer-list"),
    path(
        "inventory/stock-transfers/create/<uuid:request_uuid>/",
        stock_transfer_create,
        name="stock-transfer-create"
    ),
    path(
        "inventory/stock-transfers/<uuid:transfer_uuid>/",
        stock_transfer_detail,
        name="stock-transfer-detail"
    ),
    path(
        "inventory/stock-transfers/<uuid:transfer_uuid>/receive/",
        stock_transfer_receive,
        name="stock-transfer-receive"
    ),


    # ---------------- STOCK ADJUSTMENT ----------------
    path("inventory/stock-adjustments/", stock_adjustment_list, name="stock-adjustment-list"),
    path("inventory/stock-adjustments/create/", stock_adjustment_create, name="stock-adjustment-create"),
    path(
        "inventory/stock-adjustments/<uuid:adjustment_uuid>/",
        stock_adjustment_detail,
        name="stock-adjustment-detail"
    ),
]

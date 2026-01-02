from django.urls import path

from outlet_app.views.outlet_stock_views import (
    outlet_stock_list,
    outlet_stock_by_outlet,
    outlet_stock_detail,
    outlet_stock_by_product,
)

from outlet_app.views.sale_views import (
    sale_list,
    sale_detail,
    sale_create,
)

from outlet_app.views.sale_item_views import (
    sale_item_list,
    sale_item_detail,
    sale_item_create,
)

from outlet_app.views.sale_return_views import (
    sale_return_list,
    sale_return_by_sale,
    sale_return_create,
)

from outlet_app.views.outlet_order_request_views import (
    outlet_order_request_list,
    outlet_order_request_detail,
    outlet_order_request_create,
)

from outlet_app.views.outlet_order_request_item_views import (
    outlet_order_request_item_list,
    outlet_order_request_item_detail,
    outlet_order_request_item_create,
)

urlpatterns = [

    # --------------------
    # Outlet Stock
    # --------------------
    path(
        "outlet-stock/",
        outlet_stock_list,
        name="outlet-stock-list"
    ),
    path(
        "outlet-stock/<uuid:outlet_uuid>/",
        outlet_stock_by_outlet,
        name="outlet-stock-by-outlet"
    ),
    path(
        "outlet-stock/<uuid:outlet_uuid>/product/<uuid:product_uuid>/",
        outlet_stock_detail,
        name="outlet-stock-detail"
    ),
    path(
        "outlet-stock/<uuid:product_uuid>/",
        outlet_stock_by_product,
        name="outlet-stock-by-product"
    ),

    # --------------------
    # Sales
    # --------------------
    path(
        "sales/",
        sale_list,
        name="sale-list"
    ),
    path(
        "sales/create/",
        sale_create,
        name="sale-create"
    ),
    path(
        "sales/<uuid:sale_uuid>/",
        sale_detail,
        name="sale-detail"
    ),

    # --------------------
    # Sale Items
    # --------------------
    path(
        "sales/<uuid:sale_uuid>/items/",
        sale_item_list,
        name="sale-item-list"
    ),
    path(
        "sale-items/create/",
        sale_item_create,
        name="sale-item-create"
    ),
    path(
        "sale-items/<uuid:item_uuid>/",
        sale_item_detail,
        name="sale-item-detail"
    ),

    # --------------------
    # Sale Returns
    # --------------------
    path(
        "sale-returns/",
        sale_return_list,
        name="sale-return-list"
    ),
    path(
        "sale-returns/sale/<uuid:sale_uuid>/",
        sale_return_by_sale,
        name="sale-return-by-sale"
    ),
    path(
        "sale-returns/create/",
        sale_return_create,
        name="sale-return-create"
    ),

    # --------------------
    # Outlet Order Requests
    # --------------------
    path(
        "outlet-order-requests/",
        outlet_order_request_list,
        name="outlet-order-request-list"
    ),
    path(
        "outlet-order-requests/create/",
        outlet_order_request_create,
        name="outlet-order-request-create"
    ),
    path(
        "outlet-order-requests/<uuid:request_uuid>/",
        outlet_order_request_detail,
        name="outlet-order-request-detail"
    ),

    # --------------------
    # Outlet Order Request Items
    # --------------------
    path(
        "outlet-order-requests/<uuid:request_uuid>/items/",
        outlet_order_request_item_list,
        name="outlet-order-request-item-list"
    ),
    path(
        "outlet-order-request-items/create/",
        outlet_order_request_item_create,
        name="outlet-order-request-item-create"
    ),
    path(
        "outlet-order-request-items/<uuid:item_uuid>/",
        outlet_order_request_item_detail,
        name="outlet-order-request-item-detail"
    ),
]

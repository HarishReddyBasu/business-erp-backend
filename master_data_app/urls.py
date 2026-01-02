from django.urls import path

from master_data_app.views.brand_views import (
    list_for_brands,
    brand_update
)

from master_data_app.views.category_views import (
    category_list,
    category_update
)

from master_data_app.views.productmaster_views import (
    productmaster_list,
    productmaster_update
)

from master_data_app.views.measurementmaster_views import (
    measurementmaster_list,
    measurementmaster_update
)

from master_data_app.views.productdimension_views import (
    productdimension_list,
    productdimension_update
)

from master_data_app.views.supplier_views import (
    supplier_list,
    supplier_update
)

from master_data_app.views.productsupplier_views import (
    productsupplier_list,
    productsupplier_update
)

from master_data_app.views.customermaster_views import (
    customermaster_list,
    customermaster_update
)

from master_data_app.views.outlet_views import (
    outlet_list,
    outlet_update
)

from master_data_app.views.warehouse_views import (
    warehouse_list,
    warehouse_update
)

urlpatterns = [

    # -------- Brand --------
    path("brands/", list_for_brands),
    path("brands/<str:brand_code>/", brand_update),

    # -------- Category --------
    path("categories/", category_list),
    path("categories/<str:category_code>/", category_update),

    # -------- Product Master --------
    path("products/", productmaster_list),
    path("products/<str:product_code>/", productmaster_update),

    # -------- Measurement Master --------
    path("measurements/", measurementmaster_list),
    path("measurements/<str:measure_code>/", measurementmaster_update),

    # -------- Product Dimensions --------
    path(
        "product-dimensions/",
        productdimension_list
    ),
    path(
        "product-dimensions/<str:product_code>/<str:measure_code>/",
        productdimension_update
    ),

    # -------- Supplier --------
    path("suppliers/", supplier_list),
    path("suppliers/<str:supplier_id>/", supplier_update),

    # -------- Product Supplier --------
    path(
        "product-suppliers/",
        productsupplier_list
    ),
    path(
        "product-suppliers/<str:product_code>/<str:supplier_id>/",
        productsupplier_update
    ),

    # -------- Customer --------
    path("customers/", customermaster_list),
    path("customers/<str:customer_id>/", customermaster_update),

    # -------- Outlet --------
    path("outlets/", outlet_list),
    path("outlets/<str:store_id>/", outlet_update),

    # -------- Warehouse --------
    path("warehouses/", warehouse_list),
    path("warehouses/<str:warehouse_id>/", warehouse_update),
]

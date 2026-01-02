from inventory_app.models import StockMovement
from inventory_app.models import Stock
from django.db import transaction



def create_sale_stock_movement(sale_item):
    """
    Create stock movement for a sale item (SALE_OUT).
    """

    sale = sale_item.sale

    movement=StockMovement.objects.create(
        product=sale_item.product,
        outlet=sale.outlet,
        warehouse=None,
        movement_type="SALE_OUT",
        quantity=-sale_item.quantity,  # OUT = negative
        reference_model="SALE",
        reference_id=sale.uuid_code,
        remarks=f"Sale item {sale_item.uuid_code}",
        created_by=sale_item.created_by,
    )
    apply_stock_movement_to_stock(movement)

def create_sale_return_stock_movement(sale_return):
    """
    Create stock movement for a sale return (RETURN_IN).
    """

    sale = sale_return.sale

    movement=StockMovement.objects.create(
        product=sale_return.product,
        outlet=sale.outlet,
        warehouse=None,
        movement_type="RETURN_IN",
        quantity=sale_return.quantity,  # IN = positive
        reference_model="SALE_RETURN",
        reference_id=sale_return.uuid_code,
        remarks=f"Sale return {sale_return.uuid_code}",
        created_by=sale_return.created_by,
    )
    apply_stock_movement_to_stock(movement)

def create_grn_stock_movements(grn):
    """
    Create stock movements for a GRN (GRN_IN).
    One StockMovement per GRNItem.
    """

    for item in grn.items.all():  # related_name="items" on GRNItem
        movement=StockMovement.objects.create(
            product=item.product,
            warehouse=grn.warehouse,
            outlet=None,
            movement_type="GRN_IN",
            quantity=item.received_quantity,  # IN = positive
            reference_model="GRN",
            reference_id=grn.uuid_code,
            remarks=f"GRN {grn.grn_number}",
            created_by=grn.created_by,
        )
        apply_stock_movement_to_stock(movement)

def apply_stock_movement_to_stock(stock_movement):
    """
    Update Stock summary based on a StockMovement.
    """

    product = stock_movement.product
    warehouse = stock_movement.warehouse
    outlet = stock_movement.outlet
    qty = stock_movement.quantity

    # Safety check: exactly one location must be set
    if not warehouse and not outlet:
        raise ValueError("StockMovement must have either warehouse or outlet")

    if warehouse and outlet:
        raise ValueError("StockMovement cannot have both warehouse and outlet")

    # Find or create stock row
    stock, created = Stock.objects.get_or_create(
        product=product,
        warehouse=warehouse,
        outlet=outlet,
        defaults={"quantity": 0}
    )

    # Apply movement
    stock.quantity = stock.quantity + qty
    stock.save(update_fields=["quantity"])
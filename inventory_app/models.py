from django.db import models
from core.models import TimeStampedModel,UuidCodeModel
from master_data_app.models import ProductMaster, Warehouse, Outlet
from hr_app.models import Employee


class StockMovement(TimeStampedModel,UuidCodeModel):

    MOVEMENT_TYPE_CHOICES = [
        ("GRN_IN", "Goods Receipt"),
        ("SALE_OUT", "Sale Issue"),
        ("TRANSFER_IN", "Transfer In"),
        ("TRANSFER_OUT", "Transfer Out"),
        ("ADJUSTMENT_IN", "Adjustment Increase"),
        ("ADJUSTMENT_OUT", "Adjustment Decrease"),
        ("RETURN_IN", "Return In"),
        ("RETURN_OUT", "Return Out"),
    ]
    CODE_PREFIX = "STM"
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="stock_movements")
    # Location: one of these will be filled (not both)
    warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,null=True,blank=True,related_name="stock_movements")
    outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,null=True,blank=True,related_name="stock_movements")
    movement_type = models.CharField(max_length=20,choices=MOVEMENT_TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=12,decimal_places=3,help_text="Positive for IN, negative for OUT")
    reference_model = models.CharField(max_length=50,help_text="Source model name (GRN, Sale, Transfer, Adjustment)")
    reference_id = models.UUIDField(help_text="UUID of source document")
    remarks = models.CharField(max_length=255,blank=True)

    class Meta:
        indexes = [
            models.Index(fields=["product"]),
            models.Index(fields=["warehouse"]),
            models.Index(fields=["outlet"]),
            models.Index(fields=["reference_model", "reference_id"]),
        ]

    def __str__(self):
        location = self.warehouse or self.outlet
        return f"{self.product} | {self.quantity} | {location}"


class Stock(TimeStampedModel,UuidCodeModel):
    CODE_PREFIX = "STK"
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="stock")
    # Location (exactly one must be set)
    warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,null=True,blank=True,related_name="stocks")
    outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,null=True,blank=True,related_name="inventory_stocks")
    quantity_on_hand = models.DecimalField(max_digits=12,decimal_places=3,default=0)
    reserved_quantity = models.DecimalField(max_digits=12,decimal_places=3,default=0)

    class Meta:
        unique_together = (
            ("product", "warehouse"),
            ("product", "outlet"),
        )

    def __str__(self):
        location = self.warehouse or self.outlet
        return f"{self.product} @ {location} = {self.quantity_on_hand}"


class StockTransferRequest(TimeStampedModel,UuidCodeModel):

    STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("REQUESTED", "Requested"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
        ("CANCELLED", "Cancelled"),
        ("PARTIALLY_FULFILLED", "Partially Fulfilled"),
        ("FULFILLED", "Fulfilled"),
    ]
    CODE_PREFIX = "STH"
    request_number = models.CharField(max_length=30,unique=True)
    source_warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,related_name="outgoing_transfer_requests")
    destination_outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,related_name="incoming_transfer_requests")
    requested_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="stock_transfer_requests")
    approved_by = models.ForeignKey(Employee,on_delete=models.PROTECT,null=True,blank=True,related_name="approved_stock_transfers")
    status = models.CharField(max_length=30,choices=STATUS_CHOICES,default="DRAFT")
    remarks = models.CharField(max_length=255,blank=True)
    approved_at = models.DateTimeField(null=True,blank=True)

    def __str__(self):
        return self.request_number


class StockTransferRequestItem(TimeStampedModel,UuidCodeModel):
    CODE_PREFIX = "STI"
    transfer_request = models.ForeignKey(StockTransferRequest,on_delete=models.CASCADE,related_name="items")
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="stock_transfer_request_items")
    requested_quantity = models.DecimalField(max_digits=12,decimal_places=3)
    remarks = models.CharField(max_length=255,blank=True)

    class Meta:
        unique_together = ("transfer_request", "product")

    def __str__(self):
        return f"{self.transfer_request} | {self.product} | {self.requested_quantity}"


class StockTransfer(TimeStampedModel,UuidCodeModel):

    TRANSFER_STATUS_CHOICES = [
        ("IN_PROGRESS", "In Progress"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    ]
    CODE_PREFIX = "STR"
    transfer_number = models.CharField(max_length=30,unique=True)
    transfer_request = models.ForeignKey(StockTransferRequest,on_delete=models.PROTECT,related_name="transfers")
    source_warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,related_name="stock_transfers_out",null=True,blank=True)
    source_outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,related_name="stock_transfers_out",null=True,blank=True)
    destination_warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,related_name="stock_transfers_in",null=True,blank=True)
    destination_outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,related_name="stock_transfers_in",null=True,blank=True)
    executed_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="executed_stock_transfers")
    received_by = models.ForeignKey(Employee,on_delete=models.PROTECT,null=True,blank=True,related_name="received_stock_transfers")
    status = models.CharField(max_length=20,choices=TRANSFER_STATUS_CHOICES,default="IN_PROGRESS")
    executed_at = models.DateTimeField(auto_now_add=True)
    received_at = models.DateTimeField(null=True,blank=True)
    remarks = models.CharField(max_length=255,blank=True)

    def __str__(self):
        return self.transfer_number


class StockAdjustment(TimeStampedModel,UuidCodeModel):

    ADJUSTMENT_REASON_CHOICES = [
        ("DAMAGE", "Damaged Goods"),
        ("EXPIRY", "Expired Stock"),
        ("THEFT", "Theft / Loss"),
        ("COUNT_VARIANCE", "Stock Count Variance"),
        ("FOUND", "Found Extra Stock"),
        ("OTHER", "Other"),
    ]
    CODE_PREFIX = "STA"
    adjustment_number = models.CharField(max_length=30,unique=True)
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="stock_adjustments")
    warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,null=True,blank=True,related_name="stock_adjustments")
    outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,null=True,blank=True,related_name="stock_adjustments")
    quantity = models.DecimalField(max_digits=12,decimal_places=3,help_text="Positive = increase, Negative = decrease")
    reason = models.CharField(max_length=30,choices=ADJUSTMENT_REASON_CHOICES)
    remarks = models.CharField(max_length=255,blank=True)
    adjusted_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="stock_adjustments_done")

    def __str__(self):
        return f"{self.adjustment_number} | {self.product} | {self.quantity}"

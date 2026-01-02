from django.db import models
from core.models import TimeStampedModel, UuidCodeModel
from master_data_app.models import Outlet,ProductMaster,CustomerMaster
from hr_app.models import Employee

class OutletStock(UuidCodeModel):
    """
    Current stock snapshot for a product at an outlet.
    Derived from StockMovement.
    """

    CODE_PREFIX = "OST"
    outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,related_name="outlrt_stocks")
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="outlet_stocks")
    quantity = models.DecimalField(max_digits=12,decimal_places=3,default=0,help_text="Current available quantity at outlet")
    last_movement_at = models.DateTimeField(null=True,blank=True,help_text="Last stock movement time affecting this outlet")

    class Meta:
        unique_together = ("outlet", "product")
        indexes = [
            models.Index(fields=["outlet"]),
            models.Index(fields=["product"]),
            models.Index(fields=["outlet", "product"]),
        ]

    def __str__(self):
        return f"{self.outlet} | {self.product} | {self.quantity}"


class Sale(UuidCodeModel):
    """
    Represents a single sale transaction at an outlet (POS bill).
    """

    CODE_PREFIX = "SAL"

    SALE_STATUS_CHOICES = [
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
        ("REFUNDED", "Refunded"),
    ]

    PAYMENT_MODE_CHOICES = [
        ("CASH", "Cash"),
        ("CARD", "Card"),
        ("UPI", "UPI"),
        ("BANK", "Bank Transfer"),
        ("MIXED", "Mixed"),
    ]

    outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,related_name="sales")
    invoice_number = models.CharField(max_length=30,unique=True,help_text="POS / invoice number")
    customer = models.ForeignKey(CustomerMaster,on_delete=models.SET_NULL,null=True,blank=True,related_name="sales")
    sold_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="sales_made")
    sale_date = models.DateTimeField(auto_now_add=True,help_text="Date & time of sale")
    subtotal_amount = models.DecimalField(max_digits=12,decimal_places=2,help_text="Total before tax & discount")
    discount_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0)
    tax_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0)
    total_amount = models.DecimalField(max_digits=12,decimal_places=2,help_text="Final payable amount")
    payment_mode = models.CharField(max_length=20,choices=PAYMENT_MODE_CHOICES)
    status = models.CharField(max_length=20,choices=SALE_STATUS_CHOICES,default="COMPLETED")
    remarks = models.CharField(max_length=255,blank=True)

    def __str__(self):
        return f"{self.invoice_number} | {self.outlet}"


class SaleItem(TimeStampedModel, UuidCodeModel):
    """
    Line item for a sale transaction.
    """

    CODE_PREFIX = "SLI"
    sale = models.ForeignKey(Sale,on_delete=models.PROTECT,related_name="items")
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="sale_items")
    quantity = models.DecimalField(max_digits=12,decimal_places=3,help_text="Quantity sold")
    unit_price = models.DecimalField(max_digits=12,decimal_places=2,help_text="Price per unit at time of sale")
    discount_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0,help_text="Discount applied to this item")
    tax_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0,help_text="Tax applied to this item")
    total_amount = models.DecimalField(max_digits=12,decimal_places=2,help_text="Final amount for this line")

    def __str__(self):
        return f"{self.sale.invoice_number} | {self.product}"


class SaleReturn(TimeStampedModel, UuidCodeModel):
    """
    Represents a return against a sale item.
    """

    CODE_PREFIX = "SRN"

    RETURN_REASON_CHOICES = [
        ("DAMAGED", "Damaged"),
        ("EXPIRED", "Expired"),
        ("WRONG_ITEM", "Wrong Item"),
        ("CUSTOMER_RETURN", "Customer Return"),
        ("OTHER", "Other"),
    ]

    sale_item = models.ForeignKey(SaleItem,on_delete=models.PROTECT,related_name="returns")
    outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,related_name="sale_returns")
    returned_quantity = models.DecimalField(max_digits=12,decimal_places=3,help_text="Quantity returned")
    unit_price = models.DecimalField(max_digits=12,decimal_places=2,help_text="Unit price at time of original sale")
    tax_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0,help_text="Tax refunded for returned quantity")
    total_refund_amount = models.DecimalField(max_digits=12,decimal_places=2,help_text="Total amount refunded")
    reason = models.CharField(max_length=30,choices=RETURN_REASON_CHOICES)
    returned_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="sale_returns_processed")
    remarks = models.CharField(max_length=255,blank=True)

    def __str__(self):
        return f"Return {self.uuid_code} | {self.sale_item}"


class OutletOrderRequest(TimeStampedModel, UuidCodeModel):
    """
    Outlet stock demand request.
    """

    CODE_PREFIX = "OOR"

    REQUEST_STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("SUBMITTED", "Submitted"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
        ("FULFILLED", "Fulfilled"),
        ("CANCELLED", "Cancelled"),
    ]

    outlet = models.ForeignKey(Outlet,on_delete=models.PROTECT,related_name="order_requests")
    requested_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="outlet_order_requests")
    request_date = models.DateTimeField(auto_now_add=True,help_text="Date the request was submitted")
    status = models.CharField(max_length=20,choices=REQUEST_STATUS_CHOICES,default="DRAFT")
    expected_date = models.DateField(null=True,blank=True,help_text="Expected delivery date requested by outlet")
    remarks = models.CharField(max_length=255,blank=True)

    def __str__(self):
        return f"{self.uuid_code} | {self.outlet} | {self.status}"

class OutletOrderRequestItem(TimeStampedModel, UuidCodeModel):
    """
    Line items for outlet stock demand request.
    """

    CODE_PREFIX = "ORI"
    order_request = models.ForeignKey(OutletOrderRequest,on_delete=models.CASCADE,related_name="items")
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="outlet_order_request_items")
    requested_quantity = models.DecimalField(max_digits=12,decimal_places=3,help_text="Quantity requested by outlet")
    remarks = models.CharField(max_length=255,blank=True)

    def __str__(self):
        return f"{self.order_request.uuid_code} | {self.product}"

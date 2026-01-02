from django.db import models
from core.models import TimeStampedModel, UuidCodeModel
from master_data_app.models import Supplier,ProductMaster
from hr_app.models import Employee
from master_data_app.models import Warehouse

class PurchaseOrder(TimeStampedModel, UuidCodeModel):

    PO_STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("SENT", "Sent to Supplier"),
        ("PARTIALLY_RECEIVED", "Partially Received"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    ]
    CODE_PREFIX = "POR"
    supplier = models.ForeignKey(Supplier,on_delete=models.PROTECT,related_name="purchase_orders")
    po_date = models.DateField()
    expected_delivery_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20,choices=PO_STATUS_CHOICES,default="DRAFT")
    total_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0, null=True, blank=True)
    remarks = models.CharField(max_length=255,blank=True)
    ordered_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="purchase_orders_created")

    def __str__(self):
        return f"PO-{self.uuid_code} | {self.supplier}"


class PurchaseOrderItem(TimeStampedModel, UuidCodeModel):
    CODE_PREFIX = "POI"
    purchase_order = models.ForeignKey(PurchaseOrder,on_delete=models.CASCADE,related_name="items")
    product = models.ForeignKey(ProductMaster,on_delete=models.PROTECT,related_name="purchase_items")
    ordered_quantity = models.DecimalField(max_digits=10,decimal_places=2)
    received_quantity = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    unit_price = models.DecimalField(max_digits=10,decimal_places=2)
    total_price = models.DecimalField(max_digits=12,decimal_places=2,editable=False
    )

    def save(self, *args, **kwargs):
        self.total_price = self.ordered_quantity * self.unit_price
        super().save(*args, **kwargs)

    class Meta:
        unique_together = ("purchase_order", "product")

    def __str__(self):
        return (
            f"{self.purchase_order.uuid_code} | "
            f"{self.product.product_name}"
        )


class GRN(TimeStampedModel, UuidCodeModel):

    GRN_STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("POSTED", "Posted"),
        ("CANCELLED", "Cancelled"),
    ]
    CODE_PREFIX = "GRN"
    purchase_order = models.ForeignKey(PurchaseOrder,on_delete=models.PROTECT,related_name="grns")
    grn_date = models.DateField()
    warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,related_name="grns")
    status = models.CharField(max_length=10,choices=GRN_STATUS_CHOICES,default="DRAFT")
    received_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="grns_received")
    remarks = models.CharField(max_length=255,blank=True)

    def __str__(self):
        return f"GRN-{self.uuid_code} | PO-{self.purchase_order.uuid_code}"


class GRNItem(TimeStampedModel, UuidCodeModel):
    CODE_PREFIX = "GRI"
    grn = models.ForeignKey(GRN,on_delete=models.CASCADE,related_name="items")
    purchase_order_item = models.ForeignKey(PurchaseOrderItem,on_delete=models.PROTECT,related_name="grn_items")
    received_quantity = models.DecimalField(max_digits=10,decimal_places=2)
    remarks = models.CharField(max_length=255,blank=True)

    class Meta:
        unique_together = ("grn", "purchase_order_item")

    def __str__(self):
        return (
            f"GRN-{self.grn.uuid_code} | "
            f"{self.purchase_order_item.product.product_name}"
        )



class SupplierInvoice(TimeStampedModel, UuidCodeModel):

    INVOICE_STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("POSTED", "Posted"),
        ("CANCELLED", "Cancelled"),
        ("PAID", "Paid"),
    ]
    CODE_PREFIX = "SIV"
    supplier = models.ForeignKey(Supplier,on_delete=models.PROTECT,related_name="invoices")
    invoice_number = models.CharField(max_length=50,unique=True)
    invoice_date = models.DateField()
    grns = models.ManyToManyField(GRN,related_name="supplier_invoices")
    subtotal_amount = models.DecimalField(max_digits=12,decimal_places=2)
    tax_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0)
    discount_amount = models.DecimalField(max_digits=12,decimal_places=2,default=0)
    total_amount = models.DecimalField(max_digits=12,decimal_places=2,editable=False)
    status = models.CharField(max_length=10,choices=INVOICE_STATUS_CHOICES,default="DRAFT")
    due_date = models.DateField()
    remarks = models.CharField(max_length=255,blank=True)

    def save(self, *args, **kwargs):
        self.total_amount = (
            self.subtotal_amount
            + self.tax_amount
            - self.discount_amount
        )
        super().save(*args, **kwargs)

    def __str__(self):
        return f"INV-{self.invoice_number} | {self.supplier.supplier_business_name}"


class PaymentRecord(TimeStampedModel, UuidCodeModel):

    PAYMENT_METHOD_CHOICES = [
        ("CASH", "Cash"),
        ("BANK_TRANSFER", "Bank Transfer"),
        ("UPI", "UPI"),
        ("CHEQUE", "Cheque"),
        ("CARD", "Card"),
    ]
    PAYMENT_STATUS_CHOICES = [
        ("INITIATED", "Initiated"),
        ("SUCCESS", "Success"),
        ("FAILED", "Failed"),
        ("REVERSED", "Reversed"),
    ]
    CODE_PREFIX = "PRD"
    supplier_invoice = models.ForeignKey(SupplierInvoice,on_delete=models.PROTECT,related_name="payments")
    payment_date = models.DateField()
    amount_paid = models.DecimalField(max_digits=12,decimal_places=2)
    payment_method = models.CharField(max_length=20,choices=PAYMENT_METHOD_CHOICES)
    transaction_reference = models.CharField(max_length=100,blank=True)
    status = models.CharField(max_length=10,choices=PAYMENT_STATUS_CHOICES,default="INITIATED")
    paid_by = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="payments_made")
    remarks = models.CharField(max_length=255,blank=True)

    def __str__(self):
        return (
            f"PAY-{self.uuid_code} | "
            f"{self.supplier_invoice.invoice_number} | "
            f"{self.amount_paid}"
        )


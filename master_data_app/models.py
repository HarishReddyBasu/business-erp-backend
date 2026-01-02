from django.db import models
from core.models import TimeStampedModel,UuidCodeModel
from hr_app.models import Employee
# ==============================
# Product Models are here -----------------------------
# ==============================
class Brand(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "BRN"
    brand_name = models.CharField(max_length=25, unique=True)
    brand_type = models.CharField(max_length=50)

    def __str__(self):
        return self.brand_name

class Category(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "CAT"
    category_name = models.CharField(max_length=20, unique=True)
    parent_category = models.ForeignKey(
        "self", null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="children"
    )
    description = models.CharField(max_length=255, blank=True)
    
    def __str__(self):
        return self.category_name



class ProductMaster(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "PRM"
    product_name = models.CharField(max_length=50, db_index=True)
    description = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT)
    image_url = models.URLField(null=True, blank=True)
   
    def __str__(self):
        return self.product_name



class MeasurementMaster(UuidCodeModel,TimeStampedModel):
    WEIGHT = "WEIGHT"
    HEIGHT = "HEIGHT"
    WIDTH = "WIDTH"
    VOLUME = "VOLUME"

    MEASURE_TYPE_CHOICES = [
        (WEIGHT, "Weight"),
        (HEIGHT, "Height"),
        (WIDTH, "Width"),
        (VOLUME, "Volume"),
    ]
    CODE_PREFIX = "MRM"
    measure_name = models.CharField(max_length=50, unique=True)
    measure_type = models.CharField(max_length=20, choices=MEASURE_TYPE_CHOICES)
    uom = models.CharField(max_length=20)
    decimal_precision = models.PositiveSmallIntegerField(default=2)
    is_mandatory = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.measure_name} ({self.uom})"


class ProductDimension(TimeStampedModel):
    product = models.ForeignKey(ProductMaster, on_delete=models.CASCADE)
    measurement = models.ForeignKey(MeasurementMaster, on_delete=models.PROTECT)
    value = models.DecimalField(max_digits=10, decimal_places=3)
    
    class Meta:
        unique_together = ("product", "measurement")

    def __str__(self):
        return f"{self.product}-{self.measurement}={self.value}"

# ==============================
# product models over here ------------------------------------------
# ==============================


# ==============================
# supplier master models are here -----------------------------------
# ==============================

class Supplier(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "SPL"
    supplier_business_name = models.CharField(max_length=50, db_index=True)
    contact_person = models.CharField(max_length=50, blank=True)
    mobile_no = models.CharField(max_length=15, unique=True)
    email = models.EmailField(null=True,blank=True)
    address = models.CharField(max_length=255,blank=True)
    gst_number = models.CharField(max_length=15, unique=True)
    pan_number = models.CharField(max_length=10, unique=True)
    supplier_type = models.CharField(
        max_length=20,
        choices=[
            ("MANUFACTURER", "Manufacturer"),
            ("DISTRIBUTOR", "Distributor"),
            ("WHOLESALER", "Wholesaler"),
        ]
    )
    
    def __str__(self):
        return self.supplier_business_name


class ProductSupplier(TimeStampedModel):
    product = models.ForeignKey(ProductMaster, on_delete=models.CASCADE)
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    purchasing_price = models.DecimalField(max_digits=10, decimal_places=2)
    lead_time_days = models.PositiveIntegerField()
    minimum_order_quantity = models.PositiveIntegerField()
    return_rate = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        help_text='Return percentage for this supplier product', 
        default=0
        )

    class Meta:
        unique_together = ("product","supplier")

    def __str__(self):
        return f"{self.product}↔{self.supplier}"

# ==============================
# supplier master models over here -----------------------------------
# ==============================

# ==============================
# customer master models are here -----------------------------------
# ==============================

class CustomerMaster(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "CST"
    mobile_no = models.CharField(max_length=15, unique=True)
    customer_name = models.CharField(max_length=50, db_index=True)
    address = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    customer_type = models.CharField(
        max_length=20,
        choices=[
            ("RETAIL", "Retail"),
            ("WHOLESALE", "Wholesale"),
            ("CORPORATE", "Corporate"),
        ],
        default="RETAIL"
    )
    gst_number = models.CharField(max_length=15, blank=True)
   
    def __str__(self):
        return f"{self.customer_name} {self.mobile_no}"
# ==============================
# customer master models are over here -----------------------------------
# ==============================

# ==============================
# outlet models are here -----------------------------------
# ==============================
class Outlet(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "OLT"
    store_name = models.CharField(max_length=100, db_index=True)
    store_location = models.CharField(max_length=255)
    store_manager = models.CharField(max_length=20, null=True, blank=True) #Later need to change it to foreign key to manager
    mobile_no = models.CharField(max_length=15, unique=True)
    
    def __str__(self):
        return f"{self.store_name} ({self.uuid_code})"
# ==============================
# outlet models are over here -----------------------------------
# ==============================

# ==============================
# warehouse models are here -----------------------------------
# ==============================
class Warehouse(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "WRH"
    warehouse_name = models.CharField(max_length=100, db_index=True)
    parent_warehouse = models.ForeignKey(
        "self", 
        on_delete=models.SET_NULL, 
        null=True, blank=True,
        related_name='sub_warehouses'
        )
    warehouse_location = models.CharField(max_length=255)
    warehouse_manager = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True) #Later need to change it to foreign key to manager
    mobile_no = models.CharField(max_length=15)
    warehouse_type = models.CharField(
        max_length=50,
        choices=[
            ("CENTRAL", "Central Warehouse"),
            ("REGIONAL", "Regional Warehouse"),
        ],
        default="REGIONAL"
    )

    def __str__(self):
        return self.warehouse_name
    
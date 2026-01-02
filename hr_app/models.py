from django.db import models
from core.models import TimeStampedModel,UuidCodeModel
from django.contrib.auth.models import User

class Department(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "DEP"
    dept_name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.dept_name

class Role(UuidCodeModel,TimeStampedModel):
    # ROLE_CHOICES = [
    #     ('ADMIN','Admin'),
    #     ('HR','HR'),
    #     ('MANAGER','Manager'),
    #     ('STAFF','Staff'),
    #     ('HELPER','Helper'),
    #     ('DRIVER','Driver'),
    # ]
    CODE_PREFIX = "ROL"
    role_name = models.CharField(max_length=50, unique=True, db_index=True)
    description = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.role_name
    
class Employee(UuidCodeModel,TimeStampedModel):
    CODE_PREFIX = "GGL"
    user = models.OneToOneField(User,on_delete=models.CASCADE, unique=True, related_name="employee")
    full_name = models.CharField(max_length=20, db_index=True)
    department = models.ForeignKey(Department, on_delete=models.PROTECT)
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name="Designation")
    email = models.EmailField(unique=True)
    mobile_no = models.CharField(max_length=15, unique=True)
    address = models.CharField(max_length=255, blank=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_registered = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.uuid_code}-{self.full_name}"


class Attendance(TimeStampedModel):
    IN = "IN"
    OUT = "OUT"

    SCAN_TYPE_CHOICES = [
        (IN, "Check In"),
        (OUT, "Check Out"),
    ]
    employee = models.ForeignKey(Employee,on_delete=models.CASCADE,related_name="attendances")
    attendance_date = models.DateField()
    attendance_time = models.TimeField()  # includes seconds
    scan_type = models.CharField(max_length=3,choices=SCAN_TYPE_CHOICES)
    source = models.CharField(max_length=50,blank=True,help_text="Card reader / biometric")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("employee","attendance_date", "attendance_time", "scan_type",)
        ordering = ["attendance_date", "attendance_time"]

    def __str__(self):
        return (
            f"{self.employee.uuid_code} | "
            f"{self.attendance_date} {self.attendance_time} | "
            f"{self.scan_type}"
        )


class Leave(TimeStampedModel):

    LEAVE_STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
    ]

    employee = models.ForeignKey(Employee,on_delete=models.CASCADE,related_name="leaves")
    leave_from = models.DateField()
    leave_to = models.DateField()
    total_days = models.PositiveIntegerField(editable=False)
    reason = models.CharField(max_length=255)
    status = models.CharField(max_length=10,choices=LEAVE_STATUS_CHOICES,default="PENDING")
    action_by = models.ForeignKey(Employee,on_delete=models.SET_NULL,null=True,blank=True,related_name="approved_leaves")
    action_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        # Auto-calculate leave duration
        self.total_days = (self.leave_to - self.leave_from).days + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.employee.uuid_code} | "
            f"{self.leave_from} → {self.leave_to} | "
            f"{self.status}"
        )

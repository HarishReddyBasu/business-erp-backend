from rest_framework import serializers
from purchase_app.models import SupplierInvoice


class SupplierInvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierInvoice
        fields = [
            "uuid_code",
            "supplier",
            "invoice_number",
            "invoice_date",
            "grns",
            "subtotal_amount",
            "tax_amount",
            "discount_amount",
            "total_amount",
            "status",
            "due_date",
            "remarks",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "total_amount",
            "status",
            "created_at",
            "updated_at",
        ]

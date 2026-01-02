from rest_framework import serializers
from purchase_app.models import PaymentRecord


class PaymentRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentRecord
        fields = [
            "uuid_code",
            "supplier_invoice",
            "payment_date",
            "amount_paid",
            "payment_method",
            "transaction_reference",
            "status",
            "paid_by",
            "remarks",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "status",
            "created_at",
            "updated_at",
        ]

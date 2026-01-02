from rest_framework import serializers
from outlet_app.models import Sale


class SaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = [
            "uuid_code",
            "sale_number",
            "outlet",
            "customer",
            "sale_date",
            "total_amount",
            "payment_mode",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid_code",
            "sale_number",
            "created_at",
            "updated_at",
        ]

from rest_framework import serializers
from master_data_app.models import Supplier

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "supplier_business_name",
            "contact_person",
            "mobile_no",
            "email",
            "address",
            "gst_number",
            "pan_number",
            "supplier_type",
        ]
        read_only_fields = ["created_at","updated_at"]
        
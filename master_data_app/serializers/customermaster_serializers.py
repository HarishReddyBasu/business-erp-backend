from rest_framework import serializers
from master_data_app.models import CustomerMaster

class CustomerMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerMaster
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "mobile_no",
            "customer_name",
            "address",
            "email",
            "customer_type",
            "gst_number",
        ]
        read_only_fields = ["created_at","updated_at"]
        
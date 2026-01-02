from rest_framework import serializers
from master_data_app.models import MeasurementMaster

class MeasurementMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeasurementMaster
        fields = [
            "is_active",
            "created_at",
            "updated_at",
            "uuid_code",
            "measure_name",
            "measure_type",
            "uom",
            "decimal_precision",
            "is_mandatory",
        ]
        read_only_fields = ["created_at","updated_at"]
        
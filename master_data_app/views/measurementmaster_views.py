from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import MeasurementMaster
from master_data_app.serializers.measurementmaster_serializers import MeasurementMasterSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def measurementmaster_list(request):
    if request.method == "GET":
        measurementmaster = MeasurementMaster.objects.all()
        serializer = MeasurementMasterSerializer(measurementmaster, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = MeasurementMasterSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def measurementmaster_update(request, measure_code):
    try:
        measurementmaster = MeasurementMaster.objects.get(uuid_code = measure_code)
    except MeasurementMaster.DoesNotExist:
        return Response(
            {"message":f"measurement for this {measure_code} does noot exist"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = MeasurementMasterSerializer(measurementmaster)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = MeasurementMasterSerializer(measurementmaster,data = request.data,partial = True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        measurementmaster.is_active = False
        measurementmaster.updated_by = request.user.employee
        measurementmaster.save(
            update_fields=["is_active","updated_by"]
        )
        return Response(
            {"message":f"measurement {measure_code} deactivated successfully"},
            status= status.HTTP_200_OK
        )
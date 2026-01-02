from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import CustomerMaster
from master_data_app.serializers.customermaster_serializers import CustomerMasterSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def customermaster_list(request):
    if request.method == "GET":
        customermaster = CustomerMaster.objects.all()
        serializer = CustomerMasterSerializer(customermaster, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = CustomerMasterSerializer(data = request.data)
        
        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def customermaster_update(request, customer_id):
    try:
        customermaster = CustomerMaster.objects.get(uuid_code=customer_id)
    except CustomerMaster.DoesNotExist:
        return Response(
            {"message":f"customer {customer_id} does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == "GET":
        serializer = CustomerMasterSerializer(customermaster)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = CustomerMasterSerializer(customermaster,data = request.data,partial=True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        customermaster.is_active = False
        customermaster.updated_by = request.user.employee
        customermaster.save(
            update_fields=["is_active","updated_by"]
        )
        return Response(
            {"message":f"customer {customer_id} is deactivated"},
            status=status.HTTP_200_OK
        )
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from master_data_app.models import Outlet
from master_data_app.serializers.outlet_serializers import OutletSerializer

@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
def outlet_list(request):
    if request.method == "GET":
        outlet = Outlet.objects.all()
        serializer = OutletSerializer(outlet, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "POST":
        serializer = OutletSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
@api_view(["GET","PUT","DELETE"])
@permission_classes([IsAuthenticated])
def outlet_update(request, store_id):
    try:
        outlet = Outlet.objects.get(uuid_code=store_id)
    except Outlet.DoesNotExist:
        return Response(
            {"message":f"outlet doesnot exit with this store id {store_id}"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = OutletSerializer(outlet)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = OutletSerializer(outlet, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(
                updated_by = request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        outlet.is_active = False
        outlet.updated_by = request.user.employee
        outlet.save(
            update_fields=["is_active","updated_by"]
        )
        return Response(
            {"message":f"outlet {store_id} deactivated successfully"},
            status=status.HTTP_200_OK
        )
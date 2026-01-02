from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from purchase_app.models import PurchaseOrder
from purchase_app.serializers.purchase_order_serializers import PurchaseOrderSerializer


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def purchase_order_list(request):
    if request.method == "GET":
        purchase_orders = PurchaseOrder.objects.all()
        serializer = PurchaseOrderSerializer(purchase_orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = PurchaseOrderSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                ordered_by=request.user.employee,
                created_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def purchase_order_detail(request, uuid_code):
    try:
        purchase_order = PurchaseOrder.objects.get(uuid_code=uuid_code)
    except PurchaseOrder.DoesNotExist:
        return Response(
            {"message": "Purchase Order not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = PurchaseOrderSerializer(purchase_order)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = PurchaseOrderSerializer(
            purchase_order,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save(updated_by=request.user.employee)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        purchase_order.is_active = False
        purchase_order.updated_by = request.user.employee
        purchase_order.save(update_fields=["is_active", "updated_by"])
        return Response(
            {"message": "Purchase Order deactivated successfully"},
            status=status.HTTP_200_OK
        )
    
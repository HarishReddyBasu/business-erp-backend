from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from purchase_app.models import PurchaseOrderItem
from purchase_app.serializers.purchase_order_item_serializers import PurchaseOrderItemSerializer

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def purchase_order_item_list(request):
    if request.method == "GET":
        items = PurchaseOrderItem.objects.all()
        serializer = PurchaseOrderItemSerializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = PurchaseOrderItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user.employee
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def purchase_order_item_detail(request, uuid_code):
    try:
        item = PurchaseOrderItem.objects.get(uuid_code=uuid_code)
    except PurchaseOrderItem.DoesNotExist:
        return Response(
            {"message": "Purchase Order Item not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        serializer = PurchaseOrderItemSerializer(item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = PurchaseOrderItemSerializer(
            item,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save(updated_by=request.user.employee)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        item.is_active = False
        item.updated_by = request.user.employee
        item.save(update_fields=["is_active", "updated_by"])
        return Response(
            {"message": "Purchase Order Item deactivated successfully"},
            status=status.HTTP_200_OK
        )
